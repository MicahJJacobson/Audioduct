from pydantic import BaseModel

class SinkInput(BaseModel):
    index: int
