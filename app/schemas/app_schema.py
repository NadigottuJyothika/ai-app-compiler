from pydantic import BaseModel
from typing import List


class Field(BaseModel):
    name: str
    type: str


class Table(BaseModel):
    name: str
    fields: List[Field]