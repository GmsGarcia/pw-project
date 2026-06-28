from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Article, Like, Comment
from .forms import ArticleForm


def article_list(request):
    articles = Article.objects.all().order_by('-created_at')
    return render(request, 'articles/list.html', {'articles': articles})


def article_detail(request, pk):
    article = get_object_or_404(Article, pk=pk)
    comments = article.comments.all()
    return render(request, 'articles/detail.html', {
        'article': article,
        'comments': comments
    })


@login_required
def article_create(request):
    if not request.user.groups.filter(name='autores').exists():
        return redirect('article_list')

    form = ArticleForm(request.POST or None, request.FILES or None)

    if form.is_valid():
        article = form.save(commit=False)
        article.author = request.user
        article.save()
        return redirect('article_list')

    return render(request, 'articles/form.html', {'form': form})


@login_required
def article_update(request, pk):
    article = get_object_or_404(Article, pk=pk)

    if article.author != request.user:
        return redirect('article_list')

    form = ArticleForm(request.POST or None, request.FILES or None, instance=article)

    if form.is_valid():
        form.save()
        return redirect('article_detail', pk=pk)

    return render(request, 'articles/form.html', {'form': form})


@login_required
def article_delete(request, pk):
    article = get_object_or_404(Article, pk=pk)

    if article.author == request.user:
        article.delete()

    return redirect('article_list')


@login_required
def like_article(request, pk):
    article = get_object_or_404(Article, pk=pk)

    like, created = Like.objects.get_or_create(
        user=request.user,
        article=article
    )

    if not created:
        like.delete()

    return redirect('article_detail', pk=pk)


@login_required
def add_comment(request, pk):
    article = get_object_or_404(Article, pk=pk)

    if request.method == "POST":
        text = request.POST.get("text")
        Comment.objects.create(
            article=article,
            user=request.user,
            text=text
        )

    return redirect('article_detail', pk=pk)
