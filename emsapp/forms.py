from django import forms
from emsapp.models import empolyee,Profile
# Create your models here.
class employeeform(forms.ModelForm):
    class Meta:
        model = empolyee
        exclude = ['user']