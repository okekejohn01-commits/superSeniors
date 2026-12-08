from django.urls import path
from . import views
from blog import views as blog_views

urlpatterns = [
    path('', views.home, name='home'),
    path('profile/', views.profile, name='profile'), 
    path('blog/write/', blog_views.write_post, name='write_post'),  
   
]
