from django.conf import settings
from django.db import models


class DefaultMessage(models.Model):
    content = models.TextField("conteúdo")

    class Meta:
        verbose_name = "mensagem padrão"
        verbose_name_plural = "mensagem padrão"

    def __str__(self):
        return "Mensagem padrão"


class Template(models.Model):
    name = models.CharField("nome", max_length=100)
    file = models.FileField("modelo")

    class Meta:
        verbose_name = "modelo"
        verbose_name_plural = "modelos"

    def __str__(self):
        return self.name


class PhoneNumber(models.Model):
    subpoenaed = models.ForeignKey("Convocation", on_delete=models.CASCADE, verbose_name="convocado",
                                   blank=True, null=True, related_name="phones")
    number = models.CharField("whatsapp", max_length=14, blank=True, null=True)

    class Meta:
        verbose_name = "telefone"
        verbose_name_plural = "telefones"

    def __str__(self):
        return self.number

    def save(self, *args, **kwargs):
        if not self.pk:
            if not self.number.startswith(settings.COUNTRY_CODE):
                self.number = "55" + self.number
        super().save(*args, **kwargs)


class Convocation(models.Model):
    MR = "1"
    MRS = "2"
    GENDER = {
        MR: "o Senhor",
        MRS: "a Senhora",
    }

    PENDING = "1"
    SUCCESS = "2"
    FAIL = "3"
    STATUS = {
        PENDING: "Pendente",
        SUCCESS: "Sucesso",
        FAIL: "Falha",
    }

    control_number = models.CharField("nº de controle", max_length=20, unique=True)
    name = models.CharField("nome", max_length=255)
    gender = models.CharField("tratamento", max_length=1, choices=GENDER, blank=True, null=True)

    date = models.DateField("data")
    is_urgent = models.BooleanField("urgente", default=False, blank=True)
    status = models.CharField("status", max_length=1, choices=STATUS, default=PENDING)
    template = models.ForeignKey(Template, verbose_name="modelo", on_delete=models.SET_NULL, blank=True,
                                 null=True)
    created_at = models.DateTimeField("criado em", auto_now_add=True)

    class Meta:
        verbose_name = "citado/intimado"
        verbose_name_plural = "citados/intimados"

    def __str__(self):
        return f"{self.control_number} - {self.name}"