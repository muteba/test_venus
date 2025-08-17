from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse
from .models import Article
from .forms import ArticleForm
import datetime


def liste_article(request):
    context = {
        "article":Article.objects.all(),
    }
   
    return render(request, "gestionArticle/liste_article.html", context)
    
def detail_article(request, pk):
    context = {
        "article": get_object_or_404(Article, pk = pk)
    }
   
    return render(request, "gestionArticle/liste_article.html", context)

def ajouter_article(request):
    if request.method == 'POST':
        form = ArticleForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("gestionArticle:liste_article")
    else:
        form = ArticleForm()
    return render(request, "gestionArticle/article_form.html", {"form":form})


def modifier_article(request, pk):
    article = Article.objects.get(pk = pk)
    if request.method == 'POST':
        form = ArticleForm(request.POST, instance = article)

        if form.is_valid():
            form.save()
            return redirect("gestionArticle:liste_article")
    else:
        form = ArticleForm(instance = article)
    return render(request, "gestionArticle/article_form.html", {"form":form})

def supprimer_article(request, pk):
    article = Article.objects.get(pk = pk)
    article.delete()
    return redirect("gestionArticle:liste_article")