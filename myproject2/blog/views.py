from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse


def product_details(request,product_id,product_name):
    return HttpResponse(f"Product Name={product_name} <br> Product Id={product_id}")

def personal_details(request,name,roll):
    return HttpResponse(f"Name={name} <br> Roll no={roll}")