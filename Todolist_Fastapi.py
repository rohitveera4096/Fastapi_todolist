from fastapi import FastAPI, HTTPException ,status
from pydantic import BaseModel
from random import randrange

app = FastAPI()

def find_todos(todo_id: int):
    for todo in to_do_list:
        if todo["id"] == todo_id:
            return todo
    return None

def find_todo_index(todo_id: int):
    for index, todo in enumerate(to_do_list):
        if todo["id"] == todo_id:
            return index
    return None

class ToDoItem(BaseModel):
    id: int
    title: str
    description: str = None
    completed: bool = False

to_do_list = [{"id": 0, "title": "Sample Task", "description": "This is a sample task", "completed": False},
              {"id": 1, "title": "Another Task", "description": "This is another task", "completed": False},
              {"id": 2, "title": "Completed Task", "description": "This task is completed", "completed": True}]

@app.get("/todos/" , status_code=status.HTTP_200_OK)
def get_all_todos():
    return (
        {
            "status": "success",
            "data": to_do_list
        }
    )

@app.get("/todos/{todo_id}" , status_code=status.HTTP_200_OK)
def get_todo_by_id(todo_id: int):
    tasks = find_todos(todo_id)
    if tasks is None:
        raise HTTPException(status_code=404, detail="Task not found")
    return {
        "status": "success",
        "data": tasks
    }

@app.post("/todos/" , status_code=status.HTTP_201_CREATED)
def add_todo_item(todo: ToDoItem):
    new_todo = todo.model_dump()
    new_todo["id"] = randrange(0, 1000000)
    to_do_list.append(new_todo)
    return {
        "status": "success",
        "data": todo
    }

@app.put("/todos/{todo_id}" , status_code=status.HTTP_200_OK)
def update_todo_item(todo_id: int , updated_todo: ToDoItem):
    index = find_todo_index(todo_id)
    if index is None:
        raise HTTPException(status_code=404, detail="Task not found")
    to_do_list[index] = updated_todo.model_dump()
    return {
        "status": "success",
        "data": to_do_list[index]
    }

@app.delete("/todos/{todo_id}" , status_code=status.HTTP_204_NO_CONTENT)
def delete_todo_item(todo_id: int):
    index = find_todo_index(todo_id)
    if index is None:
        raise HTTPException(status_code=404, detail="Task not found")
    to_do_list.pop(index)
    return {
        "status": "success",
        "data": f"Task with id {todo_id} has been deleted"
    }

@app.get("/", status_code=status.HTTP_200_OK)
def root():
    return {"message": "Welcome to the To-Do List API"}
