from django.shortcuts import get_object_or_404, redirect, render
from django.contrib.auth.forms import PasswordChangeForm
from django.contrib.auth import update_session_auth_hash
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required

from post.models import Post


from .forms import UserRegisterForm, UserUpdateProfileForm
from .models import User

# Create your views here.
def register(request):
    if request.method == 'POST':
          form = UserRegisterForm(request.POST, request.FILES)

          if form.is_valid():
               form.save()
               return redirect('login')
    else:
         form = UserRegisterForm()

    return render(request, "user/register.html", {'form': form})


def login_view(request):
     if request.method == 'POST':
          form = AuthenticationForm(data=request.POST)
          if form.is_valid():
               user = form.get_user()
               login(request, user)
               return redirect('profile')
     else:
          form = AuthenticationForm()

     return render(request, 'user/login.html', {'form': form})


def logout_view(request):
     logout(request)
     return redirect('login')


@login_required
def profile_view(request):
     user_posts = Post.objects.filter(user=request.user)
     return render(request, 'user/profile.html', {'user_posts': user_posts})


@login_required
def profile_update_view(request):
     user = request.user 

     if request.method == 'POST':
          form = UserUpdateProfileForm(request.POST, request.FILES, instance=user)
          if form.is_valid():
               form.save()
               return redirect('profile')
     else:
          form = UserUpdateProfileForm(instance=user)

     return render(request, 'user/edit_profile.html', {'form': form})


@login_required
def change_password_view(request):
     user = request.user

     if request.method == 'POST':
          form = PasswordChangeForm(request.user, request.POST)
          if form.is_valid():
               user = form.save()
               update_session_auth_hash(request, user)
               return redirect('profile')
     else:
          form = PasswordChangeForm(request.user)
     
     return render(request, 'user/change_password.html', {'form': form})