# figma-mcp-integration-plugin/scripts/tests/test_figma_client.py
import pytest
import json
from unittest.mock import Mock, patch, MagicMock
import sys
import os

# 부모 디렉토리의 figma_client 모듈 임포트
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from figma_client import FigmaClient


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
        result = client.connect()

        assert result == False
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

        with pytest.raises(RuntimeError, match="Not connected"):
            client.send_command("get_document_info", {})
