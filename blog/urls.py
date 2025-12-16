from django.urls import path
from . import views

app_name = 'blog'

urlpatterns = [
    path('', views.mainpage, name='mainpage'),
    path('posts', views.post_list, name='post_list'),
    path('posts/<slug:slug>/', views.post_detail, name='post_detail'),
    path('infographics/', views.infographics, name='infographics'),
    path('infographics/i/<slug:slug>/', views.vis_detail, name='vis_detail'),
    path('categories/<slug:category_slug>/', views.categories, name='categories'),
    path('icategories/<slug:slug>/', views.info_categories, name='info_categories'),
    path('news/', views.news_list, name='news_list'),
    path('news/<slug:slug>/', views.news_detail, name='news_detail'),
    path('newscategories/<slug:news_category_slug>/', views.news_categories, name='news_categories'),
]