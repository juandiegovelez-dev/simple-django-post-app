from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render
from django.views.generic import ListView

from .forms import PostForm, RegisterForm
from .models import Post


def index(request):
    return render(request, "index.html")


def register(request):
    if request.user.is_authenticated:
        return redirect("profile")

    if request.method == "POST":
        form = RegisterForm(request.POST)

        if form.is_valid():
            login(request, form.save())
            return redirect("profile")
    else:
        form = RegisterForm()

    return render(request, "registration/register.html", {"form": form})


@login_required
def profile(request):
    return render(request, "profile.html", {"posts": request.user.posts.all()})


@login_required
def post_create(request):
    if request.method == "POST":
        form = PostForm(request.POST)

        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()

            return redirect("profile")
    else:
        form = PostForm()

    return render(request, "post_form.html", {"form": form})


class PostListView(ListView):
    model = Post
    template_name = "post_list.html"
    context_object_name = "posts"
