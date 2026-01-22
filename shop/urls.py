from django.urls import path
from .views import *
urlpatterns = [
    path('',home,name='home'),
    path('register/', register_view, name='register'),
    path('login/', login_view, name='login'),
    path('collections',collections,name='collections'),
    path('collections/<str:name>/',collection_view, name='collections'),
    path('collections/<str:category_name>/<str:product_name>/',product_details, name='product_details'),
    path('opt/',verify_otp,name='otp')
]