from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from buses.models import Bus, BusStatus
from django.contrib import messages
from .models import OperatorProfile
from django.contrib.auth import get_user_model
User = get_user_model()


from django.contrib.auth import authenticate, login

def operator_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is None:
            return render(request, 'operator/login.html', {
                'error': 'Invalid username or password'
            })

        if user.is_operator is not True:
            return render(request, 'operator/login.html', {
                'error': 'You are not an operator'
            })

        login(request, user)   # 🔥 without this redirect NEVER works
        return redirect('dashboard')

    return render(request, 'operator/login.html')



# Operator Logout
def operator_logout(request):
    logout(request)
    return redirect("operator_login")



# Dashboard (View All Buses)


@login_required(login_url='operator_login')
def dashboard(request):
    if not request.user.is_operator:
        return redirect('operator_login')
    buses = Bus.objects.filter(operator=request.user)
    return render(request, 'operator/dashboard.html', {'buses': buses})
    # return render(request, 'operator/dashboard.html')



# Add Bus
@login_required(login_url='operator_login')
def add_bus(request):
    if request.method == "POST":
        bus = Bus.objects.create(
            bus_number=request.POST["bus_number"],
            source=request.POST["source"],
            destination=request.POST["destination"],
            departure_time=request.POST["departure_time"],
            operator=request.user
        )
        BusStatus.objects.create(
            bus=bus,
            latitude=0.0,
            longitude=0.0,
            status="Not Started"
        )
        return redirect("dashboard")

    return render(request, "operator/add_bus.html")


# Update Bus Status
@login_required(login_url='operator_login')
def update_status(request, bus_id):
    status = get_object_or_404(BusStatus, bus_id=bus_id)

    if request.method == "POST":
        status.latitude = request.POST["latitude"]
        status.longitude = request.POST["longitude"]
        status.status = request.POST["status"]
        status.save()
        return redirect("dashboard")

    return render(request, "operator/update_status.html", {"status": status})


# Delete Bus
@login_required(login_url='operator_login')
def delete_bus(request, bus_id):
    bus = get_object_or_404(Bus, id=bus_id, operator=request.user)
    bus.delete()
    return redirect("dashboard")

def operator_signup(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        company = request.POST.get('company')

        if User.objects.filter(username=username).exists():
            return render(request, 'operator/signup.html', {
                'error': 'Username already exists'
            })

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password,
            is_operator=True   # 🔥 MUST BE HERE
        )

        OperatorProfile.objects.create(
            user=user,
            company_name=company_name
        )

        login(request, user)  # 🔥 session created here
        return redirect('dashboard')

    return render(request, 'operator/signup.html')
