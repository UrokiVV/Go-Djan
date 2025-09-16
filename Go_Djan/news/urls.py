# news\urls.py
from django.urls import path
from . import views

urlpatterns = [
    # DJ03
    path('news', views.news, name='news'),
]
