# news/admin.py
from django.contrib import admin

# Register your models here.
#  импорт класса News_post.
from .models import News_post

#  регистрация новой таблицы внутри проекта news.
admin.site.register(News_post)
