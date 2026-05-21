from pydantic import BaseModel, Field


class StudentCreate(BaseModel):

    name: str = Field(min_length=2, max_length=30)

    marks: int = Field(ge=0, le=100)


class StudentResponse(BaseModel):

    id: int
    name: str
    marks: int

    class Config:
        from_attributes = True