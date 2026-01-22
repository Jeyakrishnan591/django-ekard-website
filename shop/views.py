from django.shortcuts import render ,redirect
from .models import Catagory,Porduct,User_data
from django.contrib import messages
from django.core.mail import send_mail
import random

def home(request):
    return render(request,'shop/index.html')

def register_view(request):
    if request.method =='POST':
        name=request.POST.get('username')
        email=request.POST.get('email')
        password=request.POST.get('password')
        
        data=User_data.objects.create(
            username=name,
            email=email,
            password=password
            )
        return redirect('login')   
    return render(request,'shop/register.html')
            
def login_view(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')

        user = User_data.objects.filter(email=email, password=password).first()

        if user:
            otp = str(random.randint(100000, 999999))
            request.session['email'] = email
            request.session['otp'] = otp

            send_mail(
                'Your OTP',
                f'Your OTP is {otp}',
                'noreply@gmail.com',
                [email],
                fail_silently=False
            )
            return redirect('otp')
        else:
            messages.error(request, 'No such user found or invalid credentials')
            return render('login')

    return render(request,'shop/login.html')
 
def verify_otp(request):
    if request.method == 'POST':
        user_otp = request.POST.get('otp')
        stored_otp = request.session.get('otp')
        email = request.session.get('email')

        if user_otp == stored_otp:

            user = User_data.objects.get(email=email)

            request.session['user_id'] = user.id
            request.session['is_authenticated'] = True
            
            del request.session['otp']
            
            messages.success(request, 'Login successful!')
            return redirect('home')  
        else:
            messages.error(request, 'Invalid OTP. Please try again.')
            return render(request, 'shop/otp.html')

    return render(request, 'shop/otp.html')

def collections(request):
    category = Catagory.objects.all()
    return render(request, 'shop/collections/collections.html', {'category': category})

def collection_view(request,name):
    if (Catagory.objects.filter(name=name,status=0)):
        products = Porduct.objects.filter(Catagory__name=name)
        return render(request,'product/index.html',{'products':products,'category_name':name})
    else: 
        messages.warning(request, 'No such category found')
        return redirect('collection')
    
def product_details(request,category_name, product_name):
    if Catagory.objects.filter(name=category_name,status=0).exists():
        product= Porduct.objects.filter(name=product_name,status=0).first()
        if Porduct:
            return render(request, 'product/product_detailes.html',{'products':product})
        else:
            messages.warning(request, 'No such category found')
            return redirect('collections')
    else:
        messages.error(request,'no such category found')
        print('mima')
        return render(request,'shop/collections/collections.html')