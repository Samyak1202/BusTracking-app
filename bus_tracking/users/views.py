from django.shortcuts import render

# Create your views here.
from django.shortcuts import redirect
from django.contrib.auth import authenticate, login, logout
from buses.models import Bus, BusStatus
from django.contrib.auth import get_user_model
User = get_user_model()
from django.contrib import messages
from django.contrib.auth.decorators import login_required

def splash(request):
    return render(request, "user/splash.html")

def user_login(request):
    if request.method == "POST":
        username = request.POST["username"]
        password = request.POST["password"]

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect("home")
        else:
            messages.error(request, "Invalid username or password")
            return redirect("login")

    return render(request, "user/login.html")


@login_required(login_url='login')
def home(request):
    return render(request, "user/home.html")

def signup(request):
    if request.method == "POST":
        username = request.POST["username"]
        email = request.POST["email"]
        password = request.POST["password"]
        confirm_password = request.POST["confirm_password"]

        if password != confirm_password:
            messages.error(request, "Passwords do not match")
            return redirect("signup")

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect("signup")

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )
        user.save()

        messages.success(request, "Signup successful! Please login.")
        return redirect("login")

    return render(request, "user/signup.html")

def user_logout(request):
    logout(request)
    return redirect("login")


def bus_list(request):
    source = request.GET.get("source")
    destination = request.GET.get("destination")

    buses = Bus.objects.filter(source=source, destination=destination)
    return render(request, "user/bus_list.html", {"buses": buses})

def bus_details(request, bus_id):
    status = BusStatus.objects.get(bus_id=bus_id)
    return render(request, "user/bus_details.html", {"status": status})
