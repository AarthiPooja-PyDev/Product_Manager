from django.shortcuts import render
from .models import ProductDetails

# Create your views here.
def home(request):
    return render(request, 'home.html')

def userDetails(request):
    product=ProductDetails.objects.all()
    return render(request, 'user.html', {'product': product})

def typesbutton(request):
    
    Types=ProductDetails.objects.values_list('Type', flat=True).distinct()
    return render(request, 'typeselection.html', {'Types': Types})
    
def getDetails(request, t):
    details=ProductDetails.objects.filter(Type=t)
    return render(request, 'user.html', {'details': details})    