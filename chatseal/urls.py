# myproject/urls.py
from django.contrib import admin
from django.urls import path, include
from chatseal import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('allauth.urls')),
    path('signup/', views.signup_view, name='signup'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('dashboard/', views.dashboard_view, name='dashboard'),
    path('facebook/', views.facebook_view, name='facebook'),
    path('instagram/', views.instagram_view, name='instagram'),
    path('twitter/', views.twitter_view, name='twitter'),
    
    # Add the redirect URLs
    path('auth/facebook/', views.facebook_login_redirect, name='facebook_login'),
    path('auth/google/', views.google_login_redirect, name='google_login'),
    
    path('', views.login_view, name='home'),
]