from django.urls import path
from table.views import *
app_name='anything'

urlpatterns=[
    path('myData/',myData,name='myData'),
]