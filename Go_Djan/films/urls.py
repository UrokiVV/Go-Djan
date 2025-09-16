# films\urls.py
from django.urls import path
from . import views

urlpatterns = [
    # DJ04 - Films
    path('films', views.films, name='films'),
    path('add_new_film', views.add_new_film, name='add_new_film'),
    path('films01', views.films01, name='films01'),    # тест

    # path('next04', views.next04, name='next04'),
]
