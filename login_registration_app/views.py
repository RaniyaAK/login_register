# # from django.shortcuts import render

# # # Create your views here.

# # def login(request):
# #     return render(request,'login.html')

# # def register(request):
# #     return render(request,'registration.html')

# from django.shortcuts import render, redirect
# from django.contrib.auth.models import User
# from django.contrib.auth import login as auth_login, logout as auth_logout, authenticate
# from django.contrib.auth.decorators import login_required
# def register(request):
#     if request.method == 'POST':
#         username = request.POST['username']
#         email = request.POST['email']
#         password = request.POST["password"]
#         confirm_password = request.POST["confirm_password"]
#         if password == confirm_password:
#             if User.objects.filter(username=username).exists():
#                 return render(request, 'registration.html', {'error': 'Username already exists'})
#             else:
#                 user = User.objects.create_user(username=username, email=email, password=password)
#                 user.save()
#                 return redirect('login')   #  redirect to named login
#         else:
#             return render(request, 'registration.html', {'error': 'Passwords do not match'})
#     return render(request, 'registration.html')
# def login(request):
#     if request.method == 'POST':
#         username = request.POST['username']
#         password = request.POST["password"]
#         user = authenticate(request, username=username, password=password)
#         if user is not None:
#             auth_login(request, user)
#             return redirect('dashboard')
#         else:
#             return render(request, 'login.html', {'error': 'Invalid username or password'})
#     return render(request, 'login.html')
# @login_required(login_url='login')
# def dashboard(request):
#     return render(request, 'dashboard.html', {"username": request.user.username})
# def logout_view(request):
#     auth_logout(request)
#     return redirect('login')


from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import login as auth_login, logout as auth_logout, authenticate
from django.contrib.auth.decorators import login_required

def register(request):
    if request.method == 'POST':
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST["password"]
        confirm_password = request.POST["confirm_password"]

        # Password confirmation check
        if password != confirm_password:
            return render(request, 'registration.html', {'error': 'Passwords do not match'})

        # Check if username already exists
        if User.objects.filter(username=username).exists():
            return render(request, 'registration.html', {'error': 'Username already exists'})

        # Check if email already exists
        if User.objects.filter(email=email).exists():
            return render(request, 'registration.html', {'error': 'Email already registered'})

        # Create user
        user = User.objects.create_user(username=username, email=email, password=password)
        user.save()
        return redirect('login')

    return render(request, 'registration.html')


def login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST["password"]
        user = authenticate(request, username=username, password=password)
        if user is not None:
            auth_login(request, user)
            return redirect('dashboard')
        else:
            return render(request, 'login.html', {'error': 'Invalid username or password'})
    return render(request, 'login.html')


@login_required(login_url='login')
def dashboard(request):
    return render(request, 'dashboard.html', {"username": request.user.username})


def logout_view(request):
    auth_logout(request)
    return redirect('login')
