from django.shortcuts import render, get_object_or_404
from django.core.paginator import Paginator
from .models import Post, Category, InfographicCategory,InfographicPost, NewsCategory, News


def mainpage(request):
    return render(request, 'blog/mainpage.html')



def post_list(request):
    recent_infographics = InfographicPost.objects.order_by('-created_at')[:3]
    recent_news = News.objects.order_by('-created_date')[:3]
    categories = Category.objects.filter(is_active=True)
    posts = Post.objects.filter(status='published')
    paginator = Paginator(posts, 5)  # Her sayfada 5 gönderi
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    return render(request, 'blog/post_list.html', {'page_obj': page_obj, 'categories': categories, "recent_infographics":recent_infographics,"recent_news":recent_news})


def categories(request,category_slug):
    categories = Category.objects.filter(is_active=True)
    category_filter = get_object_or_404(Category, slug=category_slug)
    posts = Post.objects.filter(categories=category_filter,status='published')
    paginator = Paginator(posts, 5)  # Her sayfada 5 gönderi
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    return render(request, 'blog/post_list.html', {'page_obj': page_obj, 'categories': categories,"category_filter":category_filter.slug})

def post_detail(request, slug):
    recent_infographics = InfographicPost.objects.order_by('-created_at')[:3]
    categories = Category.objects.filter(is_active=True)
    post = get_object_or_404(Post, slug=slug, status='published')
    return render(request, 'blog/post_detail.html', {'post': post, 'categories': categories, "recent_infographics":recent_infographics})




def infographics(request):
    recent_posts = Post.objects.order_by('-created_date')[:3]
    infog_categories = InfographicCategory.objects.filter(is_active=True)
    posts = InfographicPost.objects.filter(status='published')
    paginator = Paginator(posts, 5)  # Her sayfada 5 gönderi
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    return render(request, 'blog/vis.html', {'page_obj': page_obj, 'infog_categories': infog_categories, "recent_infographics":recent_posts})


def vis_detail(request, slug):
    recent_infographics = InfographicPost.objects.order_by('-created_at')[:3]
    post = get_object_or_404(InfographicPost, slug=slug, status='published')
    return render(request, 'blog/vis_detail.html', {'post': post, "recent_infographics":recent_infographics})



def info_categories(request,slug):
    infog_categories = InfographicCategory.objects.filter(is_active=True)
    category_filter = get_object_or_404(InfographicCategory, slug=slug)
    posts = InfographicPost.objects.filter(categories=category_filter,status='published')
    paginator = Paginator(posts, 5)  # Her sayfada 5 gönderi
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    return render(request, 'blog/vis.html', {'page_obj': page_obj, 'infog_categories': infog_categories})



def news_list(request):
    categories = NewsCategory.objects.filter(is_active=True)
    news = News.objects.filter(status='published')
    paginator = Paginator(news, 5)  # Her sayfada 5 gönderi
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    return render(request, 'blog/news_list.html', {'page_obj': page_obj, 'categories': categories})


def news_detail(request, slug):
    categories = NewsCategory.objects.filter(is_active=True)
    post = get_object_or_404(News, slug=slug, status='published')
    return render(request, 'blog/news_detail.html', {'post': post, 'categories': categories})



def news_categories(request,news_category_slug):
    categories = NewsCategory.objects.filter(is_active=True)
    category_filter = get_object_or_404(NewsCategory, slug=news_category_slug)
    posts = News.objects.filter(categories=category_filter,status='published')
    paginator = Paginator(posts, 5)  # Her sayfada 5 gönderi
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    return render(request, 'blog/news_list.html', {'page_obj': page_obj, 'categories': categories,"category_filter":category_filter.slug})






