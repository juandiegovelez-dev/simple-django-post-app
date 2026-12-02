from django.contrib import admin

from .models import Post


# configuración de la interfaz de administración de Django (/admin/)
@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ("title", "author", "created_at")
    list_filter = ("created_at",)
    search_fields = ("title",)
