from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('signup/', views.signup, name='signup'),
    path('login/', auth_views.LoginView.as_view(template_name='premium/login.html'), name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('premium/', views.premium_home, name='premium_home'),
    path('premium/consultation/', views.consultation, name='consultation'),
    path('pay/', views.pay_view, name='pay'),
    path('verify-payment/<str:reference>/', views.verify_payment, name='verify_payment'),
]