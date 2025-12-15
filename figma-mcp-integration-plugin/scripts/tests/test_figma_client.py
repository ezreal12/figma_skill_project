# figma-mcp-integration-plugin/scripts/tests/test_figma_client.py
import pytest
import json
from unittest.mock import Mock, patch, MagicMock
import sys
import os

# 부모 디렉토리의 figma_client 모듈 임포트
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from figma_client import FigmaClient
from errors import (
    FigmaClientError,
    ConnectionError as FigmaConnectionError,
    ChannelJoinError,
    CommandExecutionError,
    CommandTimeoutError
)


class TestFigmaClientInit:
    """FigmaClient 초기화 테스트"""

    def test_init_default_values(self):
        """기본값으로 FigmaClient 생성"""
        client = FigmaClient()
        assert client.server_url == "ws://localhost:3055"
        assert client.channel == "default"
        assert client.timeout == 30
        assert client.connected == False


class TestFigmaClientConnection:
    """WebSocket 연결 테스트"""

    @patch('figma_client.websocket.WebSocket')
    def test_connect_success(self, mock_ws_class):
        """성공적인 연결"""
        mock_ws = MagicMock()
        mock_ws_class.return_value = mock_ws

        client = FigmaClient()
        result = client.connect()

        assert result == True
        assert client.connected == True
        mock_ws.connect.assert_called_once_with("ws://localhost:3055")

    @patch('figma_client.websocket.WebSocket')
    def test_connect_failure(self, mock_ws_class):
        """연결 실패"""
        mock_ws_class.side_effect = Exception("Connection refused")

        client = FigmaClient()

        with pytest.raises(FigmaConnectionError, match="Failed to connect"):
            client.connect()

        assert client.connected == False


class TestFigmaClientJoinChannel:
    """채널 참여 테스트"""

    @patch('figma_client.websocket.WebSocket')
    def test_join_channel_success(self, mock_ws_class):
        """성공적인 채널 참여"""
        mock_ws = MagicMock()
        mock_ws_class.return_value = mock_ws

        # 응답 메시지 설정
        response_message = json.dumps({
            "type": "system",
            "message": "Joined channel: default",
            "channel": "default"
        })
        mock_ws.recv.return_value = response_message

        client = FigmaClient()
        client.connect()
        result = client.join_channel()

        assert result == True
        mock_ws.send.assert_called()


class TestFigmaClientSendCommand:
    """명령 전송 테스트"""

    @patch('figma_client.websocket.WebSocket')
    def test_send_command_success(self, mock_ws_class):
        """성공적인 명령 전송"""
        mock_ws = MagicMock()
        mock_ws_class.return_value = mock_ws

        # 채널 참여 응답
        join_response = json.dumps({
            "type": "system",
            "message": "Joined channel: default"
        })

        # 명령 응답
        command_response = json.dumps({
            "type": "broadcast",
            "id": None,  # 실제로는 uuid 같음
            "result": {
                "pages": ["Page 1"],
                "root": {"id": "0:0"}
            }
        })

        mock_ws.recv.side_effect = [join_response, command_response]

        client = FigmaClient()
        client.connect()
        client.join_channel()

        # 두 번째 recv 호출을 위해 다시 설정
        mock_ws.recv.return_value = command_response

        result = client.send_command("get_document_info", {})

        assert isinstance(result, dict)
        mock_ws.send.assert_called()

    @patch('figma_client.websocket.WebSocket')
    def test_send_command_not_connected(self, mock_ws_class):
        """연결되지 않은 상태에서 명령 전송"""
        client = FigmaClient()

        with pytest.raises(FigmaConnectionError, match="Not connected"):
            client.send_command("get_document_info", {})


class TestFigmaClientTimeout:
    """타임아웃 처리 테스트"""

    @patch('figma_client.websocket.WebSocket')
    @patch('figma_client.datetime')
    def test_send_command_timeout(self, mock_datetime, mock_ws_class):
        """명령 타임아웃"""
        mock_ws = MagicMock()
        mock_ws_class.return_value = mock_ws

        # 시간 경과 시뮬레이션
        from datetime import datetime as real_datetime, timedelta
        start_time = real_datetime(2024, 1, 1, 0, 0, 0)
        timeout_time = start_time + timedelta(seconds=2)

        # join 응답
        join_response = json.dumps({"type": "system"})
        mock_ws.recv.side_effect = [join_response, Exception("No response")]

        # datetime.now() 호출 시퀀스
        mock_datetime.now.side_effect = [
            start_time,      # send_command의 start_time
            timeout_time     # while 루프의 현재 시간
        ]

        client = FigmaClient(timeout=1)
        client.connect()
        client.join_channel()

        with pytest.raises(CommandTimeoutError, match="timed out"):
            client.send_command("get_document_info", {})


class TestFigmaClientRetry:
    """재시도 로직 테스트"""

    @patch('figma_client.websocket.WebSocket')
    @patch('figma_client.time.sleep')
    @patch('figma_client.datetime')
    def test_send_command_with_retry_success(self, mock_datetime, mock_sleep, mock_ws_class):
        """재시도 후 성공"""
        mock_ws = MagicMock()
        mock_ws_class.return_value = mock_ws

        # join 응답
        join_response = json.dumps({"type": "system"})

        # 성공 응답 (고유한 request_id 매칭)
        success_response_template = {
            "type": "broadcast",
            "result": {"status": "ok"}
        }

        # 시간 모킹
        from datetime import datetime as real_datetime, timedelta
        start_time1 = real_datetime(2024, 1, 1, 0, 0, 0)
        timeout_time1 = start_time1 + timedelta(seconds=2)
        start_time2 = real_datetime(2024, 1, 1, 0, 0, 2)
        end_time2 = start_time2 + timedelta(seconds=0.1)

        # recv 호출 시퀀스: join, 첫번째 시도 타임아웃, 두번째 시도 성공
        def recv_side_effect():
            responses = [join_response]
            # 첫번째 시도: 타임아웃 유발
            for _ in range(10):
                responses.append(json.dumps({"type": "other", "id": "wrong"}))
            # 두번째 시도: 성공
            responses.append(json.dumps({**success_response_template, "id": "test-id"}))
            for resp in responses:
                yield resp

        recv_gen = recv_side_effect()
        mock_ws.recv.side_effect = lambda: next(recv_gen)

        # datetime.now() 호출 시퀀스
        mock_datetime.now.side_effect = [
            start_time1,     # 첫번째 시도 시작
            timeout_time1,   # 첫번째 시도 타임아웃 체크
            start_time2,     # 두번째 시도 시작
            end_time2        # 두번째 시도 성공 전 체크
        ]

        # uuid 모킹으로 일관된 request_id 생성
        with patch('figma_client.uuid.uuid4', return_value=Mock(hex='test-id')):
            with patch('figma_client.str', side_effect=lambda x: 'test-id' if hasattr(x, 'hex') else str(x)):
                client = FigmaClient(timeout=1)
                client.connect()
                client.join_channel()

                result = client.send_command_with_retry("get_document_info", {}, max_retries=2, timeout=1)

                assert result == {"status": "ok"}
                # sleep이 호출되었는지 확인 (재시도 사이)
                mock_sleep.assert_called_once_with(1)

    @patch('figma_client.websocket.WebSocket')
    @patch('figma_client.time.sleep')
    @patch('figma_client.datetime')
    def test_send_command_with_retry_all_fail(self, mock_datetime, mock_sleep, mock_ws_class):
        """모든 재시도 실패"""
        mock_ws = MagicMock()
        mock_ws_class.return_value = mock_ws

        # join 응답
        join_response = json.dumps({"type": "system"})
        mock_ws.recv.side_effect = [join_response] + [Exception("timeout")] * 10

        # 시간 모킹: 모든 시도가 타임아웃
        from datetime import datetime as real_datetime, timedelta
        times = []
        for i in range(3):
            start = real_datetime(2024, 1, 1, 0, 0, i * 2)
            timeout = start + timedelta(seconds=2)
            times.extend([start, timeout])

        mock_datetime.now.side_effect = times

        client = FigmaClient(timeout=1)
        client.connect()
        client.join_channel()

        with pytest.raises(CommandTimeoutError):
            client.send_command_with_retry("get_document_info", {}, max_retries=3, timeout=1)

        # sleep 호출 횟수 확인 (재시도 2회: 1초, 2초)
        assert mock_sleep.call_count == 2
        mock_sleep.assert_any_call(1)
        mock_sleep.assert_any_call(2)


class TestFigmaClientErrors:
    """커스텀 예외 처리 테스트"""

    @patch('figma_client.websocket.WebSocket')
    def test_connection_error(self, mock_ws_class):
        """연결 에러 처리"""
        mock_ws_class.side_effect = Exception("Connection refused")

        client = FigmaClient()
        with pytest.raises(FigmaConnectionError, match="Failed to connect"):
            client.connect()

    @patch('figma_client.websocket.WebSocket')
    def test_channel_join_error(self, mock_ws_class):
        """채널 참여 에러 처리"""
        mock_ws = MagicMock()
        mock_ws_class.return_value = mock_ws

        # 잘못된 응답 메시지
        response_message = json.dumps({
            "type": "error",
            "message": "Invalid channel"
        })
        mock_ws.recv.return_value = response_message

        client = FigmaClient()
        client.connect()

        with pytest.raises(ChannelJoinError, match="Failed to join channel"):
            client.join_channel()

    @patch('figma_client.websocket.WebSocket')
    def test_command_execution_error(self, mock_ws_class):
        """명령 실행 에러 처리"""
        mock_ws = MagicMock()
        mock_ws_class.return_value = mock_ws

        # join 응답
        join_response = json.dumps({"type": "system"})

        # 에러 응답
        error_response = json.dumps({
            "type": "broadcast",
            "id": "test-id",
            "error": "Unknown command"
        })

        mock_ws.recv.side_effect = [join_response, error_response]

        with patch('figma_client.uuid.uuid4', return_value=Mock(hex='test-id')):
            with patch('figma_client.str', side_effect=lambda x: 'test-id' if hasattr(x, 'hex') else str(x)):
                client = FigmaClient()
                client.connect()
                client.join_channel()

                with pytest.raises(CommandExecutionError, match="Unknown command"):
                    client.send_command("invalid_command", {})
