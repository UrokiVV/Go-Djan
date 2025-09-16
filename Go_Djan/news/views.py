# news/views.py
from django.shortcuts import render
from .models import News_post

# Create your views here.


def news(request):
    # all_news = News_post.objects.all()
    all_news = News_post.objects.order_by('-pub_date')
    return render(request, 'news/news.html', {'news': all_news})
