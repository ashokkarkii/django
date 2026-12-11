from django.shortcuts import render

# Create your views here.
def home(request):
    return render(request,"base.html")

def blog(request):
    context=[
        {"name":"Mohit","class":"10th"},
        {"name":"Rohit","class":"9th"},
        {"name":"Sohit","class":"8th"},
    ]
    return render(request,"blog.html",{'context':context})