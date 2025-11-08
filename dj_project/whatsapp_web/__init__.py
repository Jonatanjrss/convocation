from base64 import b64encode

import httpx


def send_message(url, payload, apikey):
    headers = {
        "apikey": apikey,
        "Content-Type": "application/json"
    }

    response = httpx.post(url, json=payload, headers=headers)

    if response.json().get('status', '') == "PENDING":
        return "PENDING"
    return "FAIL"



def send_text(phone, apikey, text, instance):
    url = f"http://evolution-api:8080/message/sendText/{instance}"

    payload = {
        "number": phone,
        "text": text,
    }
    return send_message(url, payload, apikey)


def send_file(phone, apikey, read_filename, filename, instance, mediatype="document", mimetype="application/pdf"):
    url = f"http://evolution-api:8080/message/sendMedia/{instance}"

    with open(read_filename, 'rb') as file:
        base64_contents = b64encode(file.read())
    payload = {
        "number": phone,
        "mediatype": mediatype,
        "mimetype": mimetype,
        "media": base64_contents.decode('utf-8'),
        "fileName": filename,
    }
    return send_message(url, payload, apikey)
