import time
from datetime import datetime

import pytz
from django.conf import settings

from python_odt_template import ODTTemplate
from python_odt_template.jinja import get_odt_renderer
from python_odt_template.libreoffice import libreoffice

from dj_project.core.models import DefaultMessage, Convocation
from dj_project.whatsapp.models import Whatsapp
from dj_project.whatsapp_web import send_file, send_text


def send_convocation(obj: Convocation):
    api_key = Whatsapp.objects.last().api_key

    control_number = obj.control_number.replace(".", "")

    file = f"mediafiles/convocacoes/{control_number}_rendered.pdf"

    message = "FAIL"

    for phone in obj.phones.all():

        result = send_file(phone.number, api_key, file, str(control_number)+".pdf",
                           instance=settings.WHATSAPP_INSTANCE,
                  mediatype="document", mimetype="application/pdf")

        if result == "PENDING":

            text = DefaultMessage.objects.last().content
            result = send_text(phone.number, api_key, text.format(build_greeting(), obj.get_gender_display()),
                               instance=settings.WHATSAPP_INSTANCE,)

            if result == "PENDING":
                message = "PENDING"
        time.sleep(1)
    return message


def generate_file(obj: Convocation):

    control_number = obj.control_number.replace(".", "")

    odt_renderer = get_odt_renderer(media_path="mediafiles")


    ctx = {'control_number': obj.control_number,
                       "name": obj.name,
                       "date": obj.date.strftime("%d/%m/%Y"),
                       "is_urgent": "URGENTE" if obj.is_urgent else "",
                       }

    with ODTTemplate(obj.template.file) as template:
        odt_renderer.render(
            template,
            context = ctx
        )
        template.pack(f"mediafiles/convocacoes/{control_number}_rendered.odt")
        libreoffice.convert(f"mediafiles/convocacoes/{control_number}_rendered.odt", "mediafiles/convocacoes")


def build_greeting():
    brazil_tz = pytz.timezone("America/Sao_Paulo")
    now = datetime.now(brazil_tz)
    hour = now.hour
    if 5 <= hour < 12:
        greeting = "Bom dia."
    elif 12 <= hour < 18:
        greeting = "Boa tarde."
    else:
        greeting = "Boa noite."
    return greeting