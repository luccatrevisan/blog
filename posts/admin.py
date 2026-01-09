from django.contrib import admin
from posts.models import Postagem

class ListaPostagem(admin.ModelAdmin):
    list_display = ("id", "titulo", "data_postagem")
    list_display_links = ("id", "titulo")
    list_filter = ("data_postagem", )
    list_per_page = 10
    search_fields = ["nome"]

admin.site.register(Postagem, ListaPostagem)