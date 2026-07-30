# working of api in python
# import requests
# response= requests.get("https://jsonplaceholder.typicode.com/posts")
# print(response.status_code)
# print(response.json())

# import requests
# response=requests.get("https://jsonplaceholder.typicode.com/posts")
# print(response.status_code)
# data=response.json()
# print(data)
# for row in data:
#     print(row["title"])
#     print(row["id"],"     ",row["title"])


import requests
import sqlite3
response=requests.get("https://jsonplaceholder.typicode.com/posts")
print(response.status_code)
data=response.json()
with sqlite3.connect("mydataa.db") as conn:
    cmd="insert into posts values(?,?,?)"
    lst=[]
    for row in data:
        lst.append((row["id"],row["title"],row["body"].lower()))
    conn.executemany(cmd,lst)
    conn.commit()


