from email.message import EmailMessage
import smtplib

from dotenv import load_dotenv

from config import SMTP_CONFIG


def send_mail(config, to, subject, message):
    msg = EmailMessage()
    msg["from"] = config["user"]
    msg["to"] = to
    msg["subject"] = subject
    msg.set_content(message)

    with smtplib.SMTP(config["host"], config["port"]) as server:
        if config["tls"]:
            server.starttls()
        server.login(config["user"], config["password"])
        server.send_message(msg)


if __name__ == "__main__":
    load_dotenv()
    send_mail(SMTP_CONFIG, "sender@sender.com", "subject", "Test message")
