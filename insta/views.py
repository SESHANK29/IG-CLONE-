import email
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from .forms import CustomUserCreationForm
from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin, BaseUserManager
from .models import CustomUser
from django.contrib import messages
from django.contrib.auth import authenticate
from django.contrib.auth import get_user_model
from django.contrib.auth.views import LoginView
from .forms import UserUpdateForm, ProfileUpdateForm
from .models import Post, Profile




User = get_user_model()

# ✅ Signup View
def signup_view(request):

    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST, request.FILES)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password1'])
            user.save()

            # Auto-login new user
            login(request, user)
            messages.success(request, "Account created successfully!")
            return redirect('home')
        else:
            messages.error(request, "Please correct the errors below.")
    else:
        form = CustomUserCreationForm()
    return render(request, 'insta/signup.html', {'form': form})


# ✅ Login View (custom)
def login_view(request):
    

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            messages.error(request, 'Invalid username or password')
    return render(request, 'insta/login.html')


# ✅ Optional: Class-based LoginView
class MyLoginView(LoginView):
    template_name = 'insta/login.html'
    redirect_authenticated_user = True 

@login_required
def home_view(request):
    return render(request, 'insta/home.html')


def logout_view(request):
    logout(request)
    messages.success(request, "You have been logged out successfully.")
    return redirect('login')

def explore(request):
    # Add any context if needed
    return render(request, 'insta/explore.html')

login_required
def view_profile(request, username):
    profile_user = get_object_or_404(User, username=username)
    posts = Post.objects.filter(user=profile_user).order_by("-created_at")
    return render(request, "insta/profile.html", {"profile_user": profile_user, "posts": posts})

@login_required
def home_feed(request):
    posts = Post.objects.all().order_by("-created_at")
    return render(request, "insta/posts.html", {"posts": posts})

@login_required
def edit_profile(request):
    profile, created = Profile.objects.get_or_create(user=request.user)

    if request.method == "POST":
        name = request.POST.get("name")
        bio = request.POST.get("bio")
        profile_picture = request.FILES.get("profile_picture")

        if name:
            request.user.username = name
            request.user.save()
        if bio:
            profile.bio = bio
        if profile_picture:
            profile.profile_picture = profile_picture

        profile.save()
        return redirect("settings")  # go back to settings page

    return render(request, "insta/edit_profile.html", {"profile": profile})

@login_required
def settings_view(request):
    # Safely fetch or create the Profile for the logged-in user
    profile, created = Profile.objects.get_or_create(user=request.user)

    return render(request, 'insta/settings.html', {
        'profile': profile
    })


