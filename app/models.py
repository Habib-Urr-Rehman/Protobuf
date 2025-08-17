from pydantic import BaseModel

class PersonModel(BaseModel):
    name: str
    age: int
    city: str