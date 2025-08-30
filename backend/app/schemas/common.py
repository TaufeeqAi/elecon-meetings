# common schemas
# [cite: 500]
from pydantic import BaseModel

class MessageResponse(BaseModel):
    message: str