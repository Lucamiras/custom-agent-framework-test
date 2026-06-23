from enum import Enum
from typing import Any

from pydantic import BaseModel


class ResponseTools(BaseModel):
    tool_name: str
    parameters: list[Any] | dict[Any, Any]


class ResponseModel(BaseModel):
    response_text: str | None
    tools: ResponseTools | None


class Role(Enum):
    USER = "User"
    SYSTEM = "System"
    ASSISTANT = "Assistant"
    TOOL = "Tool"


class Message(BaseModel):
    role: Role
    message: str


class Thread(BaseModel):
    message_list: list[Message] = []
