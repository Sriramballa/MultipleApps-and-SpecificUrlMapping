from django.urls import path
from csk.views import *

app_name='csk'
urlpatterns=[
    path('msd/',msd,name='msd'),
    path('raina/',raina,name='raina'),
    path('jadeja/',jadeja,name='jadeja'),
]