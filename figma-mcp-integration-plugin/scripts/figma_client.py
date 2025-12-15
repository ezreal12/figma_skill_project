# figma-mcp-integration-plugin/scripts/figma_client.py
import json
import uuid
import logging
import sys
import time
from datetime import datetime
from typing import Dict, Any, Optional
import websocket

# 커스텀 예외 import
from errors import (
    FigmaClientError,
    ConnectionError as FigmaConnectionError,
    ChannelJoinError,
    CommandExecutionError,
    CommandTimeoutError
)

# 로깅 설정
logging.basicConfig(
    level=logging.INFO,
    format='[%(asctime)s] %(levelname)s: %(message)s',
    handlers=[
        logging.FileHandler(f"{str(datetime.now().strftime('%Y%m%d_%H%M%S'))}_figma_client.log"),
        logging.StreamHandler(sys.stderr)
    ]
)
logger = logging.getLogger(__name__)


class FigmaClient:
    """WebSocket을 통해 Figma 플러그인과 통신하는 클라이언트"""

    def __init__(self, server_url: str = "localhost:3055", channel: str = "default", timeout: int = 30):
        self.server_url = f"ws://{server_url}"
        self.channel = channel
        self.timeout = timeout
        self.ws = None
        self.pending_requests: Dict[str, Any] = {}
        self.connected = False

    def connect(self) -> bool:
        """WebSocket 서버에 연결"""
        try:
            logger.info(f"Connecting to {self.server_url}")
            self.ws = websocket.WebSocket()
            self.ws.connect(self.server_url)
            self.connected = True
            logger.info("Connected successfully")
            return True
        except Exception as e:
            logger.error(f"Connection failed: {e}")
            self.connected = False
            raise FigmaConnectionError(f"Failed to connect to {self.server_url}: {e}")

    def join_channel(self) -> bool:
        """지정된 채널에 참여"""
        if not self.connected:
            raise FigmaConnectionError("Not connected to WebSocket server")

        try:
            message = {
                "type": "join",
                "channel": self.channel
            }
            logger.debug(f"Joining channel: {self.channel}")
            self.ws.send(json.dumps(message))

            # 채널 참여 확인 메시지 수신
            response = self.ws.recv()
            response_data = json.loads(response)

            if response_data.get("type") == "system":
                logger.info(f"Joined channel: {self.channel}")
                return True
            raise ChannelJoinError(f"Failed to join channel: {self.channel}")
        except ChannelJoinError:
            raise
        except Exception as e:
            logger.error(f"Failed to join channel: {e}")
            raise ChannelJoinError(f"Failed to join channel {self.channel}: {e}")

    def send_command(self, command: str, params: Dict[str, Any] = None, timeout: Optional[int] = None) -> Dict[str, Any]:
        """명령을 Figma 플러그인에 전송하고 응답 대기"""
        if not self.connected:
            raise FigmaConnectionError("Not connected to WebSocket server")

        request_id = str(uuid.uuid4())
        timeout = timeout or self.timeout

        try:
            # 명령 메시지 생성 및 전송
            message = {
                "type": "message",
                "channel": self.channel,
                "id": request_id,
                "message": {
                    "command": command,
                    "params": params or {}
                }
            }

            logger.info(f"Sending command: {command} (id: {request_id})")
            self.ws.send(json.dumps(message))

            # 응답 대기
            start_time = datetime.now()
            while (datetime.now() - start_time).total_seconds() < timeout:
                try:
                    response = self.ws.recv()
                    response_data = json.loads(response)

                    # 자신의 요청에 대한 응답인지 확인
                    if response_data.get("id") == request_id:
                        if "result" in response_data:
                            logger.info(f"Command completed: {command}")
                            return response_data.get("result")
                        elif "error" in response_data:
                            error_msg = response_data.get("error")
                            logger.error(f"Command error: {error_msg}")
                            raise CommandExecutionError(f"Command '{command}' failed: {error_msg}")
                except json.JSONDecodeError:
                    continue

            raise CommandTimeoutError(f"Command '{command}' timed out after {timeout}s")

        except (CommandExecutionError, CommandTimeoutError):
            raise
        except Exception as e:
            logger.error(f"Error sending command '{command}': {e}")
            raise CommandExecutionError(f"Error executing command '{command}': {e}")

    def send_command_with_retry(self, command: str, params: Dict[str, Any] = None,
                               max_retries: int = 3, timeout: Optional[int] = None) -> Dict[str, Any]:
        """재시도 로직이 있는 명령 전송"""
        for attempt in range(max_retries):
            try:
                return self.send_command(command, params, timeout)
            except CommandTimeoutError as e:
                if attempt < max_retries - 1:
                    wait_time = 2 ** attempt  # 지수 백오프: 1s, 2s, 4s
                    logger.warning(f"Timeout on attempt {attempt + 1}/{max_retries}, retrying in {wait_time}s")
                    time.sleep(wait_time)
                else:
                    logger.error(f"Command '{command}' failed after {max_retries} attempts")
                    raise
            except Exception as e:
                logger.error(f"Error on attempt {attempt + 1}: {e}")
                raise

    def disconnect(self):
        """WebSocket 연결 해제"""
        if self.ws:
            self.ws.close()
            self.connected = False
            logger.info("Disconnected")


# 전역 클라이언트 인스턴스
_client_instance: Optional[FigmaClient] = None


def get_client(server_url: str = "localhost:3055", channel: str = "default") -> FigmaClient:
    """전역 클라이언트 인스턴스 가져오기"""
    global _client_instance
    if _client_instance is None:
        _client_instance = FigmaClient(server_url, channel)
        _client_instance.connect()
        _client_instance.join_channel()
    return _client_instance


def send_command(command: str, params: Dict[str, Any] = None, timeout: int = 30) -> Dict[str, Any]:
    """편의 함수: 명령 전송"""
    client = get_client()
    return client.send_command(command, params, timeout)
