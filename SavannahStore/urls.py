from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('storeapp.urls')), # This tells Django to look at storeapp/urls.py
]










