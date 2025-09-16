# films/admin.py
from django.contrib import admin

# Register your models here.

#  импорт класса Films_post.
from .models import Films_post

#  регистрация новой таблицы внутри проекта news.
admin.site.register(Films_post)
