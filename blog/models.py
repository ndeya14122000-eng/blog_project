from django.db import models
from django.contrib.auth.models import User

class Auteur(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    bio = models.TextField(blank=True)

    def __str__(self):
        return self.user.username

class Categorie(models.Model):
    nom = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.nom

class Article(models.Model):
    titre = models.CharField(max_length=200)
    contenu = models.TextField()
    date_pub = models.DateTimeField(auto_now_add=True)
    auteur = models.ForeignKey(Auteur, on_delete=models.CASCADE)
    categories = models.ManyToManyField(Categorie)
    cover_image = models.ImageField(upload_to='covers/', null=True, blank=True)
    likes = models.ManyToManyField(User, related_name="articles_likes", blank=True)

    def __str__(self):
        return self.titre
    
    def nombre_likes(self):
        return self.likes.count()

class Commentaire(models.Model):
    article = models.ForeignKey(Article, on_delete=models.CASCADE, related_name="commentaires")
    auteur = models.ForeignKey(Auteur, on_delete=models.CASCADE, null=True, blank=True)
    contenu = models.TextField()
    date_pub = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Commentaire de {self.auteur} sur {self.article}"
 