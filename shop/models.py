from django.db import models
import datetime
import os

def getFileName(request,filename):
    crent_time=datetime.datetime.now().strftime("%Y%M%d : %H%M%S")
    new_filesave="%s%s"%(crent_time,filename)
    return os.path.join('Uploads',new_filesave)

class Catagory(models.Model):
    name=models.CharField(max_length=50,null=False,blank=False)
    image=models.ImageField(upload_to=getFileName,null=True,blank=True)
    description=models.TextField(max_length=150,null=False,blank=False)
    status=models.BooleanField(default=False,help_text="0-show,1-Hidden")
    created_add=models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.name
    
class Porduct(models.Model):
    Catagory=models.ForeignKey(Catagory,on_delete=models.CASCADE)
    name=models.CharField(max_length=50,null=False,blank=False)
    vendor=models.CharField(max_length=50,null=False,blank=False)
    product_image=models.ImageField(upload_to=getFileName,null=True,blank=True)
    Quantity=models.IntegerField(null=False,blank=False)
    Original_price=models.FloatField(null=False,blank=False)
    Selling_price=models.IntegerField(null=False,blank=False)
    description=models.TextField(max_length=150,null=False,blank=False)
    status=models.BooleanField(default=False,help_text="0-show,1-Hidden")
    trending=models.BooleanField(default=False,help_text="0-default,1-Trending")
    created_add=models.DateTimeField(auto_now_add=True)
    
    
    def __str__(self):
        return self.name 

class User_data(models.Model): 
    username=models.CharField(max_length=50,unique=True)
    email=models.EmailField(unique=True,blank=True)
    password=models.CharField(max_length=40,unique=True,blank=True)
    
    def __str__(self):
        return self.name

class login_data(models.Model): 
    username=models.CharField(max_length=50,unique=True)
    email=models.EmailField(unique=True,blank=True)
    password=models.CharField(max_length=40,unique=True,blank=True)
    