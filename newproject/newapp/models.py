from django.db import models

# Create your models here.
class employee(models.Model):
    username=models.CharField(max_length=10)
    firstname=models.CharField(max_length=10)
    lastname=models.CharField(max_length=10)
    salary=models.CharField(max_length=10)
    country=models.CharField(max_length=10)
    password=models.CharField(max_length=10)

class profile(models.Model):
    username=models.CharField(max_length=10)
    age=models.CharField(max_length=3)
    place=models.CharField(max_length=10)
    gender=models.CharField(max_length=10)
    email=models.CharField(max_length=12)
    password=models.CharField(max_length=12) 
    image=models.FileField(upload_to="media")

class flower(models.Model):
    name=models.CharField(max_length=10)

class colour(models.Model):
   colour_name=models.CharField(max_length=10)
   flower_id=models.ForeignKey(flower,on_delete=models.CASCADE,default="null")



    
