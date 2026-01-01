from django.shortcuts import render, redirect
# from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login, logout, authenticate
from .forms import RegisterForm, EmailLoginForm
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required

# Create your views here.

def login_view(request):
    if request.method == 'POST':
        form = EmailLoginForm(request.POST)
        if form.is_valid():
            useremail = form.cleaned_data['useremail']
            password = form.cleaned_data['password']
            try:
                user = User.objects.get(email=useremail)
                user = authenticate(request, username=user.username, password=password) 
                if user is not None:
                    login(request, user)
                    return redirect('home')  # Redirect to a success page.
                else:
                    form.add_error(None, "Invalid email or password.")
            except User.DoesNotExist:
                form.add_error(None, "User does not exists. Please Login to continue..")
    else:
        form = EmailLoginForm()
    return render(request, 'authentication/login.html', {'form': form})



@login_required
def logout_view(request):
    logout(request)
    return redirect('home')  # Redirect to home page after logout.


def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            useremail = form.cleaned_data['useremail']
            password = form.cleaned_data['password1']
            firstname = form.cleaned_data['firstname']
            lastname = form.cleaned_data['lastname']
            
            base_username = useremail.split("@")[0]
            User.objects.create_user(username=base_username, email=useremail, password=password, first_name=firstname, last_name=lastname)

            return redirect('login')
    else:
        form = RegisterForm()
    return render(request, 'authentication/register.html', {'form': form})