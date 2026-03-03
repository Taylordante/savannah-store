


from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('services/', views.services, name='services'), # Matches {% url 'services' %}
    path('gallery/', views.gallery, name='gallery'),    # Matches {% url 'gallery' %}
]





