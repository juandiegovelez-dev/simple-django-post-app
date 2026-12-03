from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .models import Post


class PostPermissionTests(TestCase):
    def setUp(self):
        self.author = User.objects.create_user("autor", password="Xyz!passw0rd789")
        self.other = User.objects.create_user("otro", password="Xyz!passw0rd789")
        self.post = Post.objects.create(
            title="Post del autor", body="contenido", author=self.author
        )

    def test_anonimo_no_puede_crear_post(self):
        r = self.client.post(
            reverse("post_create"),
            {"title": "nuevo", "body": "cuerpo", "type": "tech"},
        )

        self.assertRedirects(r, f"{reverse('login')}?next={reverse('post_create')}")
        self.assertFalse(Post.objects.filter(title="nuevo").exists())

    def test_usuario_no_puede_eliminar_post_ajeno(self):
        self.client.force_login(self.other)

        r = self.client.post(reverse("post_delete", args=[self.post.pk]))

        self.assertRedirects(r, reverse("post_detail", args=[self.post.pk]))
        self.assertTrue(Post.objects.filter(pk=self.post.pk).exists())

    def test_autor_puede_eliminar_su_post(self):
        self.client.force_login(self.author)

        r = self.client.post(reverse("post_delete", args=[self.post.pk]))

        self.assertRedirects(r, reverse("profile"))
        self.assertFalse(Post.objects.filter(pk=self.post.pk).exists())
