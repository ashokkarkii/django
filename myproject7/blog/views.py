from django.shortcuts import render
from datetime import datetime

# Create your views here.
def blog_list(request):
    blogs=[
        {"title":"Django Basics","is_featured":True,"author":"Ashok karki"},
        {"title":"Django Advanced","is_featured":False,"author":"Sujan"},
        {"title":"Django Rest framework","is_featured":False,"author":"sandesh karki"},

    ]
    context={
        "blogs":blogs,
        "today":datetime.now(),
        "html_code":"<h1>Welcome to my Blog </h1>",
       
    }
    return render(request,"home.html",context)

