from fastapi import APIRouter, Request
from shemas.shemas import  Data, Android
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
templates = Jinja2Templates(directory="C:/1605/templates")
persons = []
androids = []

router = APIRouter(tags=["Person"])

@router.post("/person_add")
def addPerson(obj:Data):
    print(obj)
    persons.append(obj)

@router.get("/main", response_class=HTMLResponse)
def mainPage(req: Request):
    return templates.TemplateResponse(name = 'index.html', request = req)
@router.get("/person_add")
def addPerson(person:Data):
   print(persons)
   persons.append(person)
   return{"Success":"true"}
@router.get("/")
def main():
    return{"success":"True"}


@router.get("/info")
def info():
    return {"name": "Maxim"}
@router.get("/getAllPersons")
def getPersons():
    return persons

@router.post("/add_android")
def addAndroid(android:Android):
    androids.append(android)
    return androids
