from django.db.models.signals import post_save
from django.dispatch import receiver
from ..models import Account
from alert_management.models import UserAlertConfig

@receiver(post_save, sender=Account)
def create_user_alert_config(sender, instance, created, **kwargs):
    if created:
        config, created = UserAlertConfig.objects.get_or_create(
            user_uuid=instance.uuid,
            defaults={
                'name': f'Cài đặt cảnh báo - {instance.username}',
                'receive_email': True,
                'receive_sms': True,
                'receive_notification': True,
                'is_enabled': True
            }
        )
        if created:
            print(f"✅ Tạo UserAlertConfig mặc định cho user: {instance.username}")