from . import views
from django.urls import path

urlpatterns = [
    path('', views.home),
    path('user.html', views.userDetails),
    path('typeselection.html', views.typesbutton),
    path('user/<str:t>', views.getDetails, name='detail')   
]