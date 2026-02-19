from django.shortcuts import render
from datetime import datetime

class User:
    def __init__(self, name, age):
        self.name = name
        self.age = age

def home(request):
    content = {
        "Name":"Rohit Kumar",
        "Age":22,
        "Skill":["Python","Django","Java","C++","C"],
        "User":User("Rohit",22),
        "blog":{
            "title":"Django Template Introduction",
            "description":"This is a Django Template Introduction",
            "Content":"<b>This is bold</b>",
            "Author":{
            "Name":"Rahul",
            "Age":22
        },
            "date":datetime(2026,2,23,10,40)
        },
        "empty_value":None,
    }
    return render(request, "blog/home.html", content)
    
