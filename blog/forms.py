from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError

from .models import Post

INPUT_CLASS = (
    "w-full rounded-lg border border-lavender-grey-300 px-3 py-2 text-sm "
    "text-lavender-grey-900 focus:outline-none focus:ring-2 focus:ring-light-green-500"
)


class StyledFormMixin:
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for field in self.fields.values():
            field.widget.attrs.setdefault("class", INPUT_CLASS)


class RegisterForm(StyledFormMixin, UserCreationForm):
    class Meta:
        model = User
        fields = ("username",)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["username"].widget.attrs["placeholder"] = "Tu usuario"


class PostForm(StyledFormMixin, forms.ModelForm):
    class Meta:
        model = Post
        fields = ("title", "type", "body")

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["title"].widget.attrs["placeholder"] = "Título de la publicación"
        self.fields["body"].widget.attrs["placeholder"] = (
            "Escribe aquí en **Markdown**..."
        )

        # EasyMDE oculta el textarea: required rompe el submit ("not focusable")
        self.fields["body"].required = False

    def clean_body(self):
        body = (self.cleaned_data.get("body") or "").strip()

        if not body:
            raise ValidationError("El contenido no puede estar vacío")

        return body


class StyledAuthenticationForm(StyledFormMixin, AuthenticationForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["username"].widget.attrs["placeholder"] = "Tu usuario"
        self.fields["password"].widget.attrs["placeholder"] = "Tu contraseña"
