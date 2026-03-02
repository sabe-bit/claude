import smtplib
from email.mime.text import MIMEText
from email.message import EmailMessage
from config import ADMIN_EMAIL, SENDER_EMAIL, SENDER_PASSWORD

def send_low_stock_email(cookie_name, size, remaining):
    msg = MIMEText(
        f"Stock for {cookie_name} size {size} has fallen to {remaining}. Please restock."
    )
    msg["Subject"] = f"Low Stock Alert: {cookie_name} {size}"
    msg["From"] = SENDER_EMAIL
    msg["To"] = ADMIN_EMAIL
    _send(SENDER_EMAIL, SENDER_PASSWORD, msg)

def send_approval_request(sender, sender_pw, username):
    link = f"http://localhost:5000/approve?username={username}"
    msg = EmailMessage()
    msg["Subject"] = "New account request"
    msg["From"] = sender
    msg["To"] = ADMIN_EMAIL
    msg.set_content(f"Username: {username}\n\nApprove here:\n{link}")
    _send(sender, sender_pw, msg)

def _send(sender, password, msg):
    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
        smtp.login(sender, password)
        smtp.send_message(msg)