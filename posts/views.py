from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required

from .models import Post, Like, Comment
from .forms import PostForm, CommentForm

from accounts.models import Profile


# ---------------- HOME ---------------- #

@login_required(login_url='/login/')
def home(request):

    if request.method == "POST":

        # Upload Post
        if "post_submit" in request.POST:

            form = PostForm(request.POST, request.FILES)

            if form.is_valid():

                post = form.save(commit=False)
                post.user = request.user
                post.save()

                return redirect('home')

        # Add Comment
        elif "comment_submit" in request.POST:

            comment_form = CommentForm(request.POST)

            if comment_form.is_valid():

                post = get_object_or_404(
                    Post,
                    id=request.POST.get("post_id")
                )

                comment = comment_form.save(commit=False)
                comment.user = request.user
                comment.post = post
                comment.save()

                return redirect('home')

    form = PostForm()
    comment_form = CommentForm()

    posts = Post.objects.all().order_by('-created_at')

    return render(request, 'home.html', {
        'form': form,
        'comment_form': comment_form,
        'posts': posts
    })


# ---------------- MY PROFILE ---------------- #

@login_required(login_url='/login/')
def profile(request):

    profile, created = Profile.objects.get_or_create(
        user=request.user
    )

    posts = Post.objects.filter(
        user=request.user
    ).order_by('-created_at')

    return render(request, 'profile.html', {
        'profile': profile,
        'posts': posts
    })


# ---------------- LIKE ---------------- #

@login_required(login_url='/login/')
def like_post(request, post_id):

    post = get_object_or_404(Post, id=post_id)

    like = Like.objects.filter(
        user=request.user,
        post=post
    )

    if like.exists():

        like.delete()

    else:

        Like.objects.create(
            user=request.user,
            post=post
        )

    return redirect('home')


# ---------------- DELETE ---------------- #

@login_required(login_url='/login/')
def delete_post(request, post_id):

    post = get_object_or_404(
        Post,
        id=post_id,
        user=request.user
    )

    post.delete()

    return redirect('profile')