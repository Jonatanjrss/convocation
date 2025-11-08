from django.contrib import admin
from django.templatetags.static import static
from django.utils.html import format_html

from dj_project.core.models import Convocation, Template, DefaultMessage, PhoneNumber
from dj_project import services


class PhoneNumberInLine(admin.TabularInline):
    model = PhoneNumber
    extra = 1


@admin.register(Convocation)
class ConvocationAdmin(admin.ModelAdmin):
    list_display = ("control_number", "name", "phone", "date", "status_icon")
    list_filter = ("status",)
    actions = ["send"]
    inlines = [PhoneNumberInLine]

    def phone(self, obj):
        return format_html("</br>".join(obj.phones.all().values_list("number", flat=True)), static(''))

    def status_icon(self, obj):
        if obj.status == Convocation.SUCCESS:
            return format_html('<img src="{}admin/img/icon-yes.svg" alt="Sucesso" title="Sucesso">', static(''))
        elif obj.status == Convocation.FAIL:
            return format_html('<img src="{}admin/img/icon-no.svg" alt="Falha" title="Falha">', static(''))
        elif obj.status == Convocation.PENDING:
            return format_html('<img src="{}admin/img/icon-unknown.svg" alt="Pendente" title="Pendente">', static(''))
        return "-"

    status_icon.short_description = "status"

    @admin.action(description="Enviar convocação")
    def send(self, request, queryset):
        for obj in queryset:
            if obj.status == Convocation.SUCCESS:
                continue

            services.generate_file(obj)
            result = services.send_convocation(obj)
            obj.status = Convocation.SUCCESS if result == "PENDING" else "FAIL"
            obj.save()


@admin.register(Template)
class TemplateAdmin(admin.ModelAdmin):
    ...


@admin.register(DefaultMessage)
class DefaultMessageAdmin(admin.ModelAdmin):
    ...