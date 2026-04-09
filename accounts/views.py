from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.shortcuts import render, redirect
from store.models import UserProfile

def register(request):
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")
        address = request.POST.get("address")
        mobile = request.POST.get("mobile")
        alternate_mobile = request.POST.get("alternate_mobile")
        profile_photo = request.FILES.get("profile_photo")

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect("register")

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        # ✅ CREATE USER PROFILE
        UserProfile.objects.create(
            user=user,
            address=address,
            mobile=mobile,
            alternate_mobile=alternate_mobile,
            profile_photo=profile_photo
        )

        messages.success(request, "Registration successful. Please login.")
        return redirect("login")

    return render(request, "accounts/register.html")


def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            messages.success(request, "Login successful")
            return redirect("index")
        else:
            messages.error(request, "Invalid username or password")

    return render(request, "accounts/login.html")

def index_view(request):
    return render(request, "store/index.html")

def logout_view(request):
    logout(request)
    return redirect("login")