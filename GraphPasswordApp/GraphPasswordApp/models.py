from django.db import models

# Create your models here.
class Register(models.Model):
    username = models.CharField(max_length=100)
    password = models.CharField(max_length=100)
    contact = models.CharField(max_length=100)
    email = models.CharField(max_length=100)
    address = models.CharField(max_length=100)
    spot1 = models.CharField(max_length=100)
    spot2 = models.CharField(max_length=100)
    spot3 = models.CharField(max_length=100)
    spot4 = models.CharField(max_length=100)
    
    class Meta:
        db_table = 'register'
