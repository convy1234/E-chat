from django.contrib import admin
from django.urls import path, include

urlpatterns = [
   path('admin/', admin.site.urls),
    path('accounts/', include('allauth.urls')),  # Allauth URLs at root level
    path('chatseal/', include('chatseal.urls')),  # Your app URLs under 
]
