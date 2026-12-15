from django.urls import path
from . import views

urlpatterns=[
    path('',views.data,name="cry"),
    path('addmarks/',views.addmarks,name="frog"),
]