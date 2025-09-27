from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User

# Create your views here.
def login_view(request):
    host = request.headers.get('Host')
    
    # Print it to console (for debugging)
    print("HTTP Host:", host)
    if request.method == 'POST':
        #we are using email as username temperarily
        username = request.POST.get('email')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            return render(request, 'accounts/login.html', {'error_message': 'Invalid credentials'})
    return render(request, 'accounts/login.html')

def signup_view(request):
    if request.method == 'POST':
        #we are using email as username temperarily
        username = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')
        if password == confirm_password:
            User.objects.create_user(username=username, password=password)
        else:
            return render(request, 'accounts/signup.html', {'error_message': 'Passwords do not match'})
        return redirect('login_view')
    return render(request, 'accounts/signup.html')

def logout_view(request):
    logout(request)
    return redirect('login_view')