from dataclasses import dataclass


@dataclass
class MCPResponse:
    success: bool
    data: any = None
    message: str = ""