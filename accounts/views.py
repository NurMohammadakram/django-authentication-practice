from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import login, authenticate, logout, update_session_auth_hash
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required

def home(request):
    return render(request, 'index.html')

@login_required
def dashboard(request):
    return render(request, 'dashboard.html')

def user_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        user = authenticate(request,username=username, password=password)
        if user:
            login(request, user)
            return redirect('dashboard')
        else:
            return HttpResponse('Invalid credentials')
        
    return render(request, 'auth/login.html')

def user_register(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
            
        User.objects.create_user(username, email, password)
        return redirect('user_login')
    
    return render(request, 'auth/register.html')

def user_logout(request):
    logout(request)
    return redirect('user_login')

@login_required
def change_password(request):
    if request.method == 'POST':
        old_password = request.POST.get('old_password')   
        new_password = request.POST.get('new_password')   
        confirm_password = request.POST.get('confirm_password')
        
        user = request.user
        if not user.check_password(old_password):
            return redirect('change_password')
        if new_password != confirm_password:
            return redirect('change_password')
        
        user.set_password(new_password)
        update_session_auth_hash(request, user)
        return redirect('dashboard')
        
    return render(request, 'auth/change_password.html')