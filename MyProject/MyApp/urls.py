from django.urls import path
from . import views


urlpatterns=[
    path('',views.Home,name='precious'),
    path('create/',views.stdForm,name='aswan'),
]