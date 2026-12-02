from email.message import EmailMessage
from os import path
import smtplib


def send_mail(config, to, subject, message, attachment=None):
    msg = EmailMessage()
    msg["from"] = config["user"]
    msg["to"] = to
    msg["subject"] = subject
    msg.set_content(message)

    if attachment:
        with open(attachment, "rb") as f:
            msg.add_attachment(
                f.read(),
                maintype="image",
                subtype="svg+xml",
                filename=path.basename(attachment),
            )

    with smtplib.SMTP(config["host"], config["port"]) as server:
        if config["tls"]:
            server.starttls()
        server.login(config["user"], config["password"])
        server.send_message(msg)
