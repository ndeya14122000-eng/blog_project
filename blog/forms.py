from django import forms
from .models import Article

class CommentaireForm(forms.Form):
    contenu = forms.CharField(
        widget=forms.Textarea(attrs={
            'rows': 5, 
            'class': 'form-control', 
            'placeholder': 'Écrivez votre commentaire ici...'
        }), 
        label='Votre commentaire'
    )

class ArticleForm(forms.ModelForm):
    class Meta:
        model = Article
        fields = ['titre', 'contenu', 'cover_image']
        labels = {
            'titre': 'Titre',
            'contenu': 'Contenu'
        }
        widgets = {
            'titre': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Titre de l\'article'
            }),
            'contenu': forms.Textarea(attrs={
                'rows': 10,
                'class': 'form-control',
                'placeholder': 'Contenu de l\'article'
            })
        }
