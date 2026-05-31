# import fastapi, uvicorn
# app = fastapi.FastAPI()
# @app.get("/")
# def main_url():
#     return ""
# if __name__ == "__main__":
#     uvicorn.run("main:app", port = 8000)

import fastapi, uvicorn
persons = []
androids = []
from shemas.shemas import Data, Android

app = fastapi.FastAPI()
@app.post("/person_add")
def addPerson(person:Data):
   print(persons)
   persons.append(person)
   return{"Success":"true"}
@app.get("/")
def main():
    return{"success":"True"}


@app.get("/info")
def info():
    return {"name": "Maxim"}
@app.get("/getAllPersons")
def getPersons():
    return persons

@app.post("/add_android")
def addAndroid(android:Android):
    androids.append(android)
    return androids



if __name__ == "__main__":
 uvicorn.run("main:app", port = 8000)
