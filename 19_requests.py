# Como hacer peticiones a APIS con python

# import urllib.request
# import json

# api_posts = "https://jsonplaceholder.typicode.com/posts"

# try:

#   response = urllib.request.urlopen(api_posts)
#   data = response.read()
#   json_data = json.loads(data.decode('utf-8'))

#   print(json_data)
#   response.close()
# except urllib.error.URLError as e :
#   print("")

# con dependencias

import requests


api_posts = "https://jsonplaceholder.typicode.com/posts"
# response = requests.get(api_posts)
# print(response.json())
# print(response.json()[0])

# POST
# post_data: dict[str, str | int] = {
#   "title": "eber",
#   "body": "Hola",
#   "userId": 3
# }

# response = requests.post(api_posts, post_data)
# print(response)
# print(response.json())

import json

def call_data():
  url = "https://jsonplaceholder.typicode.com/posts"
  headers = {
    'Content-Type': 'application/json; charset=UTF-8',
    'Authorization': f'Bearer {"token"}'
  }
  
  input_data: dict[str, str | int] = {
    "title": "eber",
    "body": "Hola",
    "userId": 3
  }
  
  response = requests.post(url, json=input_data, headers=headers)
  return response.json()

print(json.dumps( call_data(), indent=2))