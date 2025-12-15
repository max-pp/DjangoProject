from django.contrib import admin
from .models import Client, Deal, Note


@admin.register(Client)
class ClientAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "phone", "email", "created_at")
    search_fields = ("name", "phone", "email")


@admin.register(Deal)
class DealAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "client", "amount", "status", "created_at")
    list_filter = ("status",)
    search_fields = ("title", "client__name")


@admin.register(Note)
class NoteAdmin(admin.ModelAdmin):
    list_display = ("id", "deal", "created_at")
    search_fields = ("deal__title", "text")
