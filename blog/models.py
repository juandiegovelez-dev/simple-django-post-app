from django.contrib.auth.models import User
from django.db import models
from django.urls import reverse


class Post(models.Model):
    class Type(models.TextChoices):
        TECH = "tech", "Tecnología"
        COOK = "cook", "Cocina"
        GASTRO = "gastro", "Gastronomía"
        WELLNESS = "wellness", "Bienestar"
        SPORTS = "sports", "Deportes"
        TALK = "talk", "Conversación"

    title = models.CharField(max_length=200)
    body = models.TextField()
    type = models.CharField(max_length=20, choices=Type.choices, default=Type.TECH)
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name="posts")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ("-created_at",)

    def __str__(self):
        return self.title

    # helper estándar de Django que devuelve la URL canónica de un objeto.
    # construye la ruta /posts/:id.
    def get_absolute_url(self):
        return reverse("post_detail", args=[self.pk])
