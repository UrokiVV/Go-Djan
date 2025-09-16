from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import Films_post
from .forms import Films_postForm
from django.contrib.auth.decorators import login_required

# Create your views here.


def films(request):
    all_films = Films_post.objects.all()
    # print(f"all_films: {all_films}")
    # all_films = Films_post.objects.order_by('-pub_date')
    return render(request, 'films/films.html', {'films': all_films})


def films01(request):                                 # тест /films01
    s2 = "<h2>Приложение 'films'</h2>"
    s3 = "<h3>Страница '/films01' - начало просмотра фильмов</h3>"
    return HttpResponse(s2 + s3)


@login_required
def add_new_film(request):
    # print(f"--- add_new_film(request) --- request.method = {request.method}")
    error = ""
    if request.method == 'POST':
        # print("add_new_film: POST")
        form = Films_postForm(request.POST)  # Сюда пишется информация от user;a
        if form.is_valid():
            # print("form.save()")
            form.save()
            return redirect('films')
        else:
            error = "ERROR: " +form.errors.as_text()
            print(error)

    # print("add_new_film: GET")
    form = Films_postForm()
    # print("add_new_film: form")
    return render(request, 'films/add_new_film.html', {'form': form, 'error': error})
    # return render(request, 'films/add_new_post.html')
