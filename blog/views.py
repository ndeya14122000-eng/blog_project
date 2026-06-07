from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from .models import Article, Commentaire, Auteur
from .forms import CommentaireForm, ArticleForm


def liste_articles(request):
    articles = Article.objects.all().order_by('-date_pub')
    return render(request, 'blog/liste_articles.html', {'articles': articles})


def detail_article(request, article_id):
    article = get_object_or_404(Article, id=article_id)
    commentaires = article.commentaires.all()

    if request.method == 'POST':
        form = CommentaireForm(request.POST)
        if form.is_valid():
            contenu = form.cleaned_data['contenu']
            auteur_obj = None
            if request.user.is_authenticated:
                try:
                    auteur_obj = request.user.auteur
                except Auteur.DoesNotExist:
                    auteur_obj = None

            Commentaire.objects.create(article=article, auteur=auteur_obj, contenu=contenu)
            return redirect('detail_article', article_id=article.id)
    else:
        form = CommentaireForm()

    return render(request, 'blog/detail_article.html', {
        'article': article,
        'commentaires': commentaires,
        'form': form,
    })


@login_required(login_url='admin:login')
def aimer_article(request, article_id):
    article = get_object_or_404(Article, id=article_id)
    
    if request.user in article.likes.all():
        article.likes.remove(request.user)
        liked = False
    else:
        article.likes.add(request.user)
        liked = True
    
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return JsonResponse({
            'liked': liked,
            'nombre_likes': article.nombre_likes()
        })
    
    return redirect('detail_article', article_id=article.id)


@login_required(login_url='admin:login')
def modifier_article(request, article_id):
    article = get_object_or_404(Article, id=article_id)
    
    # Vérifier que l'utilisateur est l'auteur
    if request.user.auteur != article.auteur:
        return redirect('liste_articles')
    
    if request.method == 'POST':
        form = ArticleForm(request.POST, request.FILES, instance=article)
        if form.is_valid():
            form.save()
            return redirect('detail_article', article_id=article.id)
    else:
        form = ArticleForm(instance=article)
    
    return render(request, 'blog/formulaire_article.html', {
        'form': form,
        'titre_page': 'Modifier l\'article'
    })


@login_required(login_url='admin:login')
def supprimer_article(request, article_id):
    article = get_object_or_404(Article, id=article_id)
    
    # Vérifier que l'utilisateur est l'auteur
    if request.user.auteur != article.auteur:
        return redirect('liste_articles')
    
    if request.method == 'POST':
        article.delete()
        return redirect('liste_articles')
    
    # Afficher une confirmation si GET
    return render(request, 'blog/confirmer_suppression.html', {'article': article})
