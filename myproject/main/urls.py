from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('about/', views.about, name='about'),
    path('collections/', views.collections, name='collections'),
    path('blog/', views.blog, name='blog'),
    path('locator/', views.locator, name='locator'),
]