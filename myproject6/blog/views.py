from django.shortcuts import render
from datetime import datetime
# Create your views here.
def blog_details(request):

    context={
        "title":"My second templates post",
        "descriptions":"django is a high-level python web framework",
        "author": None,
        "created_at": datetime(2025,8,19,10,30),
        "comments_count":5,
        "tags":["Django","Python","Web Development"],
        "number":100,
        
        }
    return render(request,"blog/home.html",context)
    

    