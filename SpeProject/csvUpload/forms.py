from django import forms
from django.forms import fields
from .models import csvList

class csvForm(forms.ModelForm):
    class Meta:
        model = csvList
        fields = {'file_name',}