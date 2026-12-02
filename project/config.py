import os


SMTP_CONFIG = {
    "host": os.getenv("SMTP_HOST", "localhost"),
    "port": int(os.getenv("SMTP_PORT", "1025")),
    "tls": int(os.getenv("SMTP_TLS", "0")),
    "user": os.environ["SMTP_USER"],
    "password": os.environ["SMTP_PASSWORD"],
}
