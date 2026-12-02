from django.contrib.auth import login
from django.shortcuts import redirect, render
from django.views.generic import ListView

from .forms import RegisterForm
from .models import Post


def index(request):
    return render(request, "index.html")


def register(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            login(request, form.save())
            return redirect("index")
    else:
        form = RegisterForm()
    return render(request, "registration/register.html", {"form": form})


class PostListView(ListView):
    model = Post
    template_name = "post_list.html"
    context_object_name = "posts"
