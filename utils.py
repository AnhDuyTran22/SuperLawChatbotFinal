import random
from django.core.cache import cache
from django.core.mail import send_mail
from django.conf import settings


def generate_and_send_otp(email: str, purpose: str, timeout: int = 300) -> bool:
    """
    Tạo và gửi mã OTP tới email người dùng.
    Trả về True nếu gửi email thành công, ngược lại False.
    """

    otp = str(random.randint(100000, 999999))
    cache.set(f"otp:{purpose}:{email}", otp, timeout=timeout)

    # Tùy chỉnh subject/message theo mục đích
    otp_messages = {
        'signup': {
            'subject': 'Xác thực tài khoản',
            'message': f'Mã OTP để xác thực tài khoản của bạn là: {otp}',
        },
        'change_email': {
            'subject': 'Xác nhận thay đổi email',
            'message': f'Mã OTP để xác nhận email mới là: {otp}',
        },
    }

    default_message = {
        'subject': 'Mã xác thực OTP',
        'message': f'Mã OTP của bạn là: {otp}',
    }

    content = otp_messages.get(purpose, default_message)

    try:
        send_mail(
            subject=content['subject'],
            message=content['message'],
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[email],
            fail_silently=False,
        )
        return True
    except Exception as e:
        print(f"Error sending email to {email}: {e}")
        return False
