from . import views
from django.urls import path
urlpatterns = [
    path('', views.home),
    path('user.html', views.userDetails),
    
]