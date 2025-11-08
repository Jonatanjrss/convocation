from django.db import models


class Whatsapp(models.Model):
    api_key = models.CharField("api key", max_length=255)

    def __str__(self):
        return "api key"
