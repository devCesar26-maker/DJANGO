from django import forms
from .models import Dados, Entry


class DadoForm(forms.ModelForm):
    class Meta:
        model=Dados
        fields=['texto']
        labels={'texto':''}


class EntryForm(forms.ModelForm):
    class Meta:
        model=Entry
        fields=['texto']
        labels={'texto': ''}
        widgets={'texto': forms.Textarea(attrs={'cols':80})}

        