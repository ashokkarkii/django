from django.shortcuts import render
from datetime import datetime
# Create your views here.

class User:
    def __init__(self,username,age):
        self.username= username
        self.age=age


def home(request):

    context={
        'name':'Ashok karki',
        'age':25,
        'skill':["python","django","react"],
        'user':User("kumar",30),
        'blog':{
            "title":"Django Template Intro",
            "content":"<b>This is Blod </b>",
            "createdat": datetime(2025,8,18,10,30),

        },
        "empty_value":None,

    }
    return render(request,"home.html",context)


