from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from .models import CustomUser

def login_view(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')
        user = authenticate(request, username=email, password=password)
        
        if user is not None:
            if user.role == 'worker':
                login(request, user)
                return redirect('home')
            else:
                error_message = 'This login page is for workers only. Please use the appropriate login page.'
                return render(request, 'accounts/login.html', {'error_message': error_message})
        else:
            return render(request, 'accounts/login.html', 
                        {'error_message': 'Invalid email or password'})
    
    return render(request, 'accounts/login.html')

def lab_login_view(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')
        user = authenticate(request, username=email, password=password)
        
        if user is not None:
            if user.role == 'lab':
                login(request, user)
                return redirect('home')
            else:
                error_message = 'This login page is for laboratory accounts only. Please use the appropriate login page.'
                return render(request, 'accounts/lab-login.html', {'error_message': error_message})
        else:
            return render(request, 'accounts/lab-login.html', 
                        {'error_message': 'Invalid email or password'})
    
    return render(request, 'accounts/lab-login.html')

def signup_view(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')
        
        if password == confirm_password:
            if not CustomUser.objects.filter(email=email).exists():
                user = CustomUser.objects.create_user(
                    username=email,
                    email=email,
                    password=password,
                    role='worker'
                )
                return redirect('login_view')
            else:
                return render(request, 'accounts/signup.html', 
                            {'error_message': 'Email already exists'})
        else:
            return render(request, 'accounts/signup.html', 
                        {'error_message': 'Passwords do not match'})
    
    return render(request, 'accounts/signup.html')

def lab_signup_view(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')
        
        if password == confirm_password:
            if not CustomUser.objects.filter(email=email).exists():
                user = CustomUser.objects.create_user(
                    username=email,
                    email=email,
                    password=password,
                    role='lab'
                )
                return redirect('lab_login')
            else:
                return render(request, 'accounts/lab-signup.html', 
                            {'error_message': 'Email already exists'})
        else:
            return render(request, 'accounts/lab-signup.html', 
                        {'error_message': 'Passwords do not match'})
    
    return render(request, 'accounts/lab-signup.html')

def logout_view(request):
    logout(request)
    return redirect('login_view')