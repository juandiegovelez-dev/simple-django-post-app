from django.urls import path

from . import views

urlpatterns = [
    path("", views.PostListView.as_view(), name="post_list"),
    path("<int:pk>/", views.post_detail, name="post_detail"),
    path("<int:pk>/eliminar/", views.post_delete, name="post_delete"),
]
