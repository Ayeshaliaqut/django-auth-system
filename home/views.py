from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout


def index(request):
    if request.user.is_anonymous:
        return redirect("/login/")
    return render(request, "index.html")


def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            auth_login(request, user)
            return redirect("/")
        else:
            return render(request, "login.html")

    # ✅ THIS LINE FIXES YOUR ERROR
    return render(request, "login.html")


def logout_view(request):
    auth_logout(request)
    return render(request, "logout.html")
