import requests 
import sys
import json

if(len(sys.argv) != 2 ):
    sys.exit()
else :
    response = requests.get("https://jsonplaceholder.typicode.com/todos/1")
    print(response.json())

    # POST - create a new todo
    new_todo = {"userId": 1, "title": "Learn requests", "completed": False}
    response = requests.post("https://jsonplaceholder.typicode.com/todos", json=new_todo)
    print("POST", response.status_code, response.json())

    # PUT - replace todo 1
    updated = {"userId": 1, "id": 1, "title": "Learn requests (done!)", "completed": True}
    response = requests.put("https://jsonplaceholder.typicode.com/todos/1", json=updated)
    print("PUT", response.status_code, response.json())
