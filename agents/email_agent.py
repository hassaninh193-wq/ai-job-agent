import smtplib
from email.message import EmailMessage
import os


class EmailAgent:

    def send(self, to_email, subject, body, cv_path):

        msg = EmailMessage()

        msg["Subject"] = subject
        msg["From"] = os.getenv("EMAIL_USER")
        msg["To"] = to_email

        msg.set_content(body)

        with open(cv_path, "rb") as f:
            data = f.read()

        msg.add_attachment(
            data,
            maintype="application",
            subtype="pdf",
            filename="HASSANIN_ALI_CV.pdf"
        )

        server = smtplib.SMTP_SSL(
            "smtp.gmail.com",
            465
        )

        server.login(
            os.getenv("EMAIL_USER"),
            os.getenv("EMAIL_PASSWORD")
        )

        server.send_message(msg)

        server.quit()

        return True
