from pydantic import BaseModel


class PlayerCreate(BaseModel):
    name: str


class PlayerResponse(BaseModel):
    id: int
    name: str

    class Config:
        from_attributes = True


class EventCreate(BaseModel):
    type: str
    detail: str


class EventResponse(BaseModel):
    id: int
    type: str
    detail: str
    timestamp: str
    player_id: int

    class Config:
        from_attributes = True


class PlayerFullResponse(BaseModel):
    id: int
    name: str
    events: list[EventResponse]

    class Config:
        from_attributes = True