from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Entries(BaseModel):
    entry_type: Optional[str]=None
    name: Optional[str]=None
    description: Optional[str]=None
    value: Optional[float]=None
    date_recorded: Optional[datetime.date]=None
    email: Optional[str]=None
    address: Optional[str]=None
    quantity: Optional[int]=None
    age: Optional[int]=None


class ReadEntries(BaseModel):
    entry_type: Optional[str]=None
    name: Optional[str]=None
    description: Optional[str]=None
    value: Optional[float]=None
    date_recorded: Optional[datetime.date]=None
    email: Optional[str]=None
    address: Optional[str]=None
    quantity: Optional[int]=None
    age: Optional[int]=None
    class Config:
        from_attributes = True




class PostEntries(BaseModel):
    entry_type: Optional[str]=None
    name: Optional[str]=None
    description: Optional[str]=None
    value: Optional[Any]=None
    date_recorded: Optional[Any]=None
    email: Optional[str]=None
    address: Optional[str]=None
    quantity: Optional[int]=None
    age: Optional[int]=None

    class Config:
        from_attributes = True



class PutEntriesId(BaseModel):
    id: Optional[int]=None
    entry_type: Optional[str]=None
    name: Optional[str]=None
    description: Optional[str]=None
    value: Optional[Any]=None
    date_recorded: Optional[Any]=None
    email: Optional[str]=None
    address: Optional[str]=None
    quantity: Optional[int]=None
    age: Optional[int]=None

    class Config:
        from_attributes = True

