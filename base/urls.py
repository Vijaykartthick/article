from django.urls import path
from .views import *

urlpatterns=[
    path('',home,name='home'),
    path('about/',about,name='about'),
    path('event/',event,name='event'),
    path('gym/',sport,name='sport'),
    path('news/',news,name='news'),
    path('read/<int:id>/',read,name='read'),

]