"""
Figma Client Custom Exceptions

이 모듈은 Figma WebSocket 클라이언트의 커스텀 예외를 정의합니다.
"""


class FigmaClientError(Exception):
    """Base Figma Client error"""
    pass


class ConnectionError(FigmaClientError):
    """WebSocket 연결 에러"""
    pass


class ChannelJoinError(FigmaClientError):
    """채널 참여 에러"""
    pass


class CommandExecutionError(FigmaClientError):
    """명령 실행 에러"""
    pass


class CommandTimeoutError(CommandExecutionError):
    """명령 타임아웃"""
    pass
