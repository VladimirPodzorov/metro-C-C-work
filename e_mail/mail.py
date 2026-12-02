from typing import List
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

from flask_app.common.mail_action import StockRequest

SMTP_USER = "vladimir.podzorov@metro-cc.ru"
SMTP_HOST = "smtp.yandex.ru"
SMTP_PASSWORD = "..."
SMTP_PORT = 587


def text_check(sum_rub: str) -> str:
    if sum_rub[0] == "1":
        return f"{sum_rub[0]} млн"
    if len(sum_rub) == 5:
        return "50 тыс"
    return f"{sum_rub[:3]} тыс"


def body_text(data: List) -> str:
    text = ""
    for item in data:
        if isinstance(item, StockRequest):
            text += f"  • Request: {item.request}\n  • Store: {item.store}\n  • Supplier: {item.supp}\n  • Subsys: {item.subsys}\n  • Descr: {item.descr}\n  • Box qty: {item.qty}\n  • Deliv NNBP: {item.nnbp}\n  • Order_reason: {item.order_reason}\n  • Comments: {item.comments}\n\n"

    return text


def sent_email(data, recipients, store_number) -> None:
    with smtplib.SMTP(SMTP_HOST, SMTP_PORT) as server:
        server.starttls()
        server.login(SMTP_USER, SMTP_PASSWORD)
        email = MIMEMultipart()
        email["Subject"] = (
            f"Подтверждение СМ на заказ свыше 50 т.руб NF ТЦ{store_number}"
        )
        cc_email = "mdsp-ordering@metro-cc.ru"
        recip = ", ".join(recipients)
        email["From"] = SMTP_USER
        email["To"] = recip
        email["Cc"] = cc_email

        all_recipients = [recip, cc_email]

        text = MIMEText(
            f"Добрый день, коллеги.\n"
            f"Просьба прислать согласование СМ на сток-реквест свыше 50 тыс.руб. ниже.\n\n {body_text(data)}"
            f"Best regards\n"
            f"Vladimir Podzorov\n"
            f"Supply Planning Analyst\n"
            f"Supply Chain Department\n"
            f"METRO Russia\n"
            f"Leningradskoye Shosse, 71 G bldg. 2\n"
            f"125445 Moscow\n"
            f"vlaimir.podzorov@metro-cc.ru"
        )

        email.attach(text)
        message = email.as_string()

        server.sendmail(SMTP_USER, all_recipients, message)
