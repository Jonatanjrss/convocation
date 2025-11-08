from django.contrib import admin
from dj_project.whatsapp.models import Whatsapp


@admin.register(Whatsapp)
class WhatsappAmin(admin.ModelAdmin):
    list_display = ("api_key",)