import smtplib, ssl
from email.message import EmailMessage
from dotenv import load_dotenv
import logging, os
from excel import sheeting
from log_config import logs
from mimetypes import guess_type


def mailing():
    load_dotenv()
    logs()
    try:
        my_mail = os.environ.get("MAIL")
        password = os.environ.get("MAIL_PASSWORD")

        data = {
            "To": "boahendenis@yahoo.com", # thats my personel mail if you may??
            "From": my_mail,
            "Subject": "Scrapped Shoe From Online Store",
        }
        content = "Scrapped Product Details from Online Store to Mail..."
        html = """
                    <!doctype html>
        <html lang="en">
          <head>
            <meta charset="UTF-8" />
            <meta name="viewport" content="width=device-width, initial-scale=1.0" />
            <title>Email Bot</title>
          </head>
          <body style="font-family: Verdana, Geneva, Tahoma, sans-serif;line-height: 11px;">
            <b style="color: rgb(0, 191, 255)">Weekly Invoices</b>
            <p style="font-weight: 500; font-size: 0.9rem">
              The weekly Invoices generated and managed By Email_Bot
            </p>
            <p style="color: #3031328b; font-size: 0.8rem">
              this message is sent by Bot...Do Not Reply
            </p>
            <p style="color: #3031328b; font-size: 0.6rem">created By Dennis...</p>
          </body>
        </html>
        
        """

        path, file_name = sheeting()
        file = path / file_name
        maintype,sub = guess_type(file_name)[0].split('/')
        mail = EmailMessage()
        for key, value in data.items():
            mail[key] = value
        mail.set_content(content)
        mail.add_alternative(html, subtype="html")
        mail.add_attachment(
            file.read_bytes(),
            maintype=maintype,
            subtype=sub,
            filename=file_name,
        )

        context = ssl.create_default_context()

        with smtplib.SMTP_SSL(
            host="smtp.gmail.com", port=465, timeout=3000, context=context
        ) as server:
            server.login(my_mail, password)
            server.send_message(mail)
        return True
    except Exception:
        logging.exception("error with mailing")
        return False


if __name__ == "__main__":
    mailing()
