from fastapi import APIRouter, Path, HTTPException, status, Request, Depends
from pydantic import BaseModel
from model import Todo, TodoItem, TodoItems
from fastapi.templating import Jinja2Templates


todo_router = APIRouter()

todo_list = []


templates = Jinja2Templates(directory="templates/")



@todo_router.post("/todo")
async def todoAppend(request : Request ,todo : Todo = Depends(Todo.as_form)):
    todo.id = len(todo_list) + 1
    todo_list.append(todo)
    return templates.TemplateResponse("todo.html", {"request" : request, "todos" : todo_list})



@todo_router.get("/todo", response_model=TodoItems)
async def todoList(request : Request):
    return templates.TemplateResponse("todo.html", {"request" : request, "todos" : todo_list})



@todo_router.get("/todo/{todo_id}")
async def todoGet(request : Request, todo_id : int = Path(..., title="the id of the TODO to retrieve")):
    for td in todo_list:
        if todo_id == td.id:
            return templates.TemplateResponse("todo.html", {"request" : request, "todo" : td}) 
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


@todo_router.delete("/todo/{todo_id}/delete")
async def deleteTodoItemForm(request : Request, todo_id : int = Path(..., title="delete todo via form")):

    print(f"DELETE REQUEST: Trying to delete todo {todo_id}")  # Отладочный вывод

    for i in range(len(todo_list)):
        if todo_list[i].id == todo_id:
            todo_list.pop(i)
            return templates.TemplateResponse("todo.html", {"request" : request, "todo" : todo_list[i]})
        
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="todo id doesnt exist")




@todo_router.delete("/todo")
async def deleteTodoItem():
    todo_list.clear()
    return {"message :" : "todo list clear successfuly!"}


