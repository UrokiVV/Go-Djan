# films/models.py
from django.db import models

# Create your models here.
class Films_post(models.Model):
    name = models.CharField('Название фильма', max_length=120)
    description = models.TextField('Описание фильма')
    year = models.IntegerField('Год выпуска')
    comment = models.TextField('Отзыв')

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'Фильм'
        verbose_name_plural = 'Фильмы'
