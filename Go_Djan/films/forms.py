# films/forms.py
from .models import Films_post
from django.forms import ModelForm


class Films_postForm(ModelForm):
    class Meta:
        model = Films_post
        fields = ['name', 'description', 'year', 'comment']
