from django.forms import ModelForm
from .models import Marks

class AddMarksForm(ModelForm):
    class Meta:
        model=Marks
        fields='__all__'
