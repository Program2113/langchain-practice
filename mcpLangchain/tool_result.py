from typing import Any, Literal, Optional
from pydantic import BaseModel


class ToolResult(BaseModel):
    ok: bool
    result: Optional[Any] = None
    error_code: Optional[str] = None
    message: Optional[str] = None
    retryable: bool = False