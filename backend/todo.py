from fastapi import APIRouter, Path, HTTPException, status
from pydantic import BaseModel
from model import Todo, TodoItem, TodoItems


todo_router = APIRouter()


    

todo_list : list[Todo] = []


@todo_router.post("/todo", status_code=201)
async def todoAppend(todo : Todo)->dict:
    todo_list.append(todo)
    return {"message" : "todo added successfuly!"}



@todo_router.get("/todo", response_model=TodoItems)
async def todoList()->dict:
    return {"todos" : todo_list}



@todo_router.get("/todo/{todo_id}")
async def todoGet(todo_id : int = Path(..., title="the id of the TODO to retrieve")):
    for td in todo_list:
        if todo_id == td.id:
            return td 
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="todo id doesnt exist")



@todo_router.put("/todo/{item_id}")
async def todoUpdate(todo_data : TodoItem, item_id : int  = Path(..., title="the id of the TODO to update")) -> dict:
    for td in todo_list:
        if td.id == item_id:
            td.item = todo_data.item
            return {"message: " : "todo updated successfuly"}
        
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="todo id doesnt exist")



@todo_router.delete("/todo/{todo_id}")
async def deleteTodoItem(todo_id : int = Path(..., title="delete todo")):
    for i in range(len(todo_list)):
        if todo_list[i].id == todo_id:
            todo_list.pop(i)
            return {"message: " :"todo list deleted succsefuly!"}
        
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="todo id doesnt exist")


@todo_router.delete("/todo")
async def deleteTodoItem():
    todo_list.clear()
    return {"message :" : "todo list clear successfuly!"}


