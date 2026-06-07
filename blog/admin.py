from django.contrib import admin
from .models import Auteur, Categorie, Article, Commentaire

admin.site.register(Auteur)
admin.site.register(Categorie)
admin.site.register(Article)
admin.site.register(Commentaire)
