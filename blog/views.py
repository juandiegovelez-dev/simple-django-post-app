from django.shortcuts import render
from django.views.generic import ListView

from .models import Post


def index(request):
    return render(request, "index.html")


class PostListView(ListView):
    model = Post
    template_name = "post_list.html"
    context_object_name = "posts"
