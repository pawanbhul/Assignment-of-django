from django.db import models

# Create your models here.

class Employee(models.Model):
    name=models.CharField(max_length=50,null=True,blank=True)
    age=models.IntegerField(default=18)
    city=models.CharField(max_length=50,default="dhng")
    salary=models.IntegerField()
    email=models.CharField(max_length=100,unique=True)
    is_active=models.BooleanField(default=True)

    def __str__(self):
        return self.name
    
