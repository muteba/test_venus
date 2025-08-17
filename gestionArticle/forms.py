from django import forms
from .models import Article

class ArticleForm(forms.ModelForm):
    class Meta:
        model = Article
        fields = ['designation']
        widgets = {
            'designation': forms.TextInput(attrs={'class': 'form-control'}),
        }