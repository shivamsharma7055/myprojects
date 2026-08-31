from fastapi_mail import ConnectionConfig, FastMail, MessageSchema, MessageType
from pydantic import EmailStr, BaseModel
from typing import List
from src.utils.settings import setting

conf = ConnectionConfig(
    MAIL_USERNAME=setting.MAIL_USERNAME,
    MAIL_PASSWORD=setting.MAIL_PASSWORD,
    MAIL_FROM=setting.MAIL_FROM,
    MAIL_PORT=465,
    MAIL_SERVER="smtp.gmail.com",
    MAIL_FROM_NAME = "Shivam sharma",
    MAIL_STARTTLS=False,
    MAIL_SSL_TLS=True,
    USE_CREDENTIALS=True,
    VALIDATE_CERTS=True,
)

async def simple_send(emails: List[str]):
    message = MessageSchema(
        subject="Registration",
        recipients=emails,
        body="<p>Thanks for Registration in our Task management app</p>",
        subtype=MessageType.html,
    )
    await FastMail(conf).send_message(message)
    return {"message": "email has been sent"}
