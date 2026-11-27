from pydantic import BaseModel, Field

class NewSession(BaseModel):
    pass

class SessionResponse(BaseModel):
    pass

class NewMessage(BaseModel):
    pass

class MessageResponse(BaseModel):
    pass