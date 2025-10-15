from django.db import models

# Create your models here.
class ProductDetails(models.Model):
    name=models.CharField(max_length=50)
    price=models.IntegerField()
    Description=models.TextField()
    Type=models.CharField(max_length=25)

    