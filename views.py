from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from .forms import SignUpForm, PostForm, CommentForm, ProfileForm
from .models import Post, Like, Follow

def feed(request):
    posts = Post.objects.select_related("author").prefetch_related("likes", "comments__author")
    return render(request, "network/feed.html", {
        "posts": posts,
        "post_form": PostForm(),
        "comment_form": CommentForm(),
    })

def signup(request):
    if request.user.is_authenticated:
        return redirect("feed")
    form = SignUpForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = form.save()
        login(request, user)
        messages.success(request, "Welcome to SocialHub!")
        return redirect("feed")
    return render(request, "network/signup.html", {"form": form})

def profile(request, username):
    person = get_object_or_404(User, username=username)
    profile_obj, _ = person.profile.__class__.objects.get_or_create(user=person)
    is_following = request.user.is_authenticated and Follow.objects.filter(follower=request.user, following=person).exists()
    return render(request, "network/profile.html", {
        "person": person, "profile_obj": profile_obj,
        "posts": person.posts.select_related("author").prefetch_related("likes", "comments__author"),
        "followers_count": person.follower_links.count(),
        "following_count": person.following_links.count(),
        "is_following": is_following,
        "profile_form": ProfileForm(instance=profile_obj),
    })

@login_required
@require_POST
def create_post(request):
    form = PostForm(request.POST)
    if form.is_valid():
        post = form.save(commit=False)
        post.author = request.user
        post.save()
        messages.success(request, "Your post is live.")
    else:
        messages.error(request, "Please write a post (up to 1,000 characters).")
    return redirect(request.META.get("HTTP_REFERER") or "feed")

@login_required
@require_POST
def delete_post(request, post_id):
    post = get_object_or_404(Post, pk=post_id, author=request.user)
    post.delete()
    messages.success(request, "Post deleted.")
    return redirect("feed")

@login_required
@require_POST
def add_comment(request, post_id):
    post = get_object_or_404(Post, pk=post_id)
    form = CommentForm(request.POST)
    if form.is_valid():
        comment = form.save(commit=False)
        comment.post, comment.author = post, request.user
        comment.save()
    return redirect(request.META.get("HTTP_REFERER") or "feed")

@login_required
@require_POST
def toggle_like(request, post_id):
    post = get_object_or_404(Post, pk=post_id)
    like, created = Like.objects.get_or_create(post=post, user=request.user)
    if not created:
        like.delete()
    return redirect(request.META.get("HTTP_REFERER") or "feed")

@login_required
@require_POST
def toggle_follow(request, username):
    person = get_object_or_404(User, username=username)
    if person != request.user:
        follow, created = Follow.objects.get_or_create(follower=request.user, following=person)
        if not created:
            follow.delete()
    return redirect("profile", username=username)

@login_required
@require_POST
def edit_profile(request):
    form = ProfileForm(request.POST, instance=request.user.profile)
    if form.is_valid():
        form.save()
        messages.success(request, "Profile updated.")
    return redirect("profile", username=request.user.username)
