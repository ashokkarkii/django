from django.urls import path
from . import views

urlpatterns=[
    path("product/<int:product_id>/<str:product_name>/",views.product_details,name="product_details"),
    path("personal/<str:name>/<int:roll>/",views.personal_details,name="personal_details"),
]