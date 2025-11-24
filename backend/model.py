from typing import List 

from pydantic import BaseModel


class Item(BaseModel):
    item : str
    status : str 

    class Config:
        schema_extra = {
            "example": {
                "id": 1,
                "item": "Example schema!"
            }
        }



class Todo(BaseModel):
    id : int
    item : str  

    class Config:
        schema_extra = {
            "example" : 
            { 
                "id" : 1,
                "item" : "example schema"
            }
        }


class TodoItem(BaseModel):
    item : str 

    class Config:
        schema_extra = {
            "example" : 
            {"item" : "task"}
        }


class TodoItems(BaseModel):
    todos : List[TodoItem]

    class Config:
        schema_extra = {
            "example" : {
                "todos" : 
                [
                    {
                        "item " : "example schema 1"
                    },
                    {
                        "item " : "example schema 2"
                    }
                ]
            }
        }

