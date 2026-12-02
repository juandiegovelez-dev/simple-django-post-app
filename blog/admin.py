from django.contrib import admin

from .models import Post


# configuración de la interfaz de administración de Django (/admin/)
@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ("title", "type", "author", "created_at")
    list_filter = ("type", "created_at")
    search_fields = ("title",)
