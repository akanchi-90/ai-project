import requests 
import sys
import json

if(len(sys.argv) != 2 ):
    sys.exit()
else :
    response = requests.get("https://jsonplaceholder.typicode.com/todos/1")
    print(response.json())
