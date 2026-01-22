from django.contrib import admin
from .models import Catagory,Porduct

class AdminCatagor(admin.ModelAdmin):
    list_display=['name','created_add']
class Adminproduct(admin.ModelAdmin):
    list_display=['name','created_add']

admin.site.register(Catagory,Adminproduct)
admin.site.register(Porduct,Adminproduct )
