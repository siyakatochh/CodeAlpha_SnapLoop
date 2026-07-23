from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST

from .models import Profile
from .forms import ProfileForm
from posts.models import Post


# ---------------- REGISTER ---------------- #

def register_view(request):

    if request.method == "POST":

        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")
        confirm_password = request.POST.get("confirm_password")

        if password != confirm_password:
            return render(request, "register.html", {
                "error": "Passwords do not match."
            })

        if User.objects.filter(username=username).exists():
            return render(request, "register.html", {
                "error": "Username already exists."
            })

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        Profile.objects.create(user=user)

        return redirect("/login/")

    return render(request, "register.html")


# ---------------- LOGIN ---------------- #

def login_view(request):

    if request.user.is_authenticated:
        return redirect("/")

    if request.method == "POST":

        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(request, user)

            return redirect("/")

        else:

            return render(request, "login.html", {
                "error": "Invalid Username or Password"
            })

    return render(request, "login.html")


# ---------------- LOGOUT ---------------- #

@require_POST
@login_required(login_url="/login/")
def logout_view(request):

    logout(request)

    return redirect("/login/")


# ---------------- EDIT PROFILE ---------------- #

@login_required(login_url="/login/")
def edit_profile(request):

    profile, created = Profile.objects.get_or_create(
        user=request.user
    )

    if request.method == "POST":

        form = ProfileForm(
            request.POST,
            request.FILES,
            instance=profile
        )

        if form.is_valid():

            form.save()

            return redirect("/profile/")

    else:

        form = ProfileForm(instance=profile)

    return render(request, "edit_profile.html", {
        "form": form
    })


# ---------------- SEARCH USERS ---------------- #

@login_required(login_url="/login/")
def search_users(request):

    query = request.GET.get("q", "")

    users = []

    if query:
        users = User.objects.filter(
            username__icontains=query
        ).exclude(id=request.user.id)

    return render(request, "search.html", {
        "users": users,
        "query": query
    })


# ---------------- USER PROFILE ---------------- #

@login_required(login_url="/login/")
def user_profile(request, username):

    user = get_object_or_404(
        User,
        username=username
    )

    profile, created = Profile.objects.get_or_create(
        user=user
    )

    posts = Post.objects.filter(
        user=user
    ).order_by("-created_at")

    is_following = request.user in profile.followers.all()

    return render(request, "user_profile.html", {
        "profile_user": user,
        "profile": profile,
        "posts": posts,
        "is_following": is_following,
    })


# ---------------- FOLLOW / UNFOLLOW ---------------- #

@login_required(login_url="/login/")
def follow_user(request, username):

    user = get_object_or_404(
        User,
        username=username
    )

    if user == request.user:
        return redirect("user_profile", username=username)

    profile, created = Profile.objects.get_or_create(
        user=user
    )

    if request.user in profile.followers.all():

        profile.followers.remove(request.user)

    else:

        profile.followers.add(request.user)

    return redirect("user_profile", username=username)