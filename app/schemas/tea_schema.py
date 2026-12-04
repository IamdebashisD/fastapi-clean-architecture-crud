from pydantic import BaseModel, StringConstraints
from typing import Optional, Any, Annotated

SanitizedString = Annotated[str, StringConstraints(strip_whitespace=True, to_lower=True, min_length=1)]

class TeaCreate(BaseModel):
    """Schema for incoming creation payload. No ID required!"""
    name: SanitizedString
    origin: SanitizedString

class TeaBase(BaseModel):
    id: str
    name: str
    origin: str
        
class ApiResponseEnvelope(BaseModel):
    success: bool
    status_code: int
    message: str
    data: Optional[Any] = None
    error: Optional[Any] = None
    
    