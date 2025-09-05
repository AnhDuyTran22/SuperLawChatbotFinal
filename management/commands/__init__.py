from django.core.management.base import BaseCommand
from account.models import Account
from uuid import uuid4

class Command(BaseCommand):
    help = 'Tạo nhiều user Account để test chức năng gửi alert'

    def add_arguments(self, parser):
        parser.add_argument(
            '--total',
            type=int,
            default=2,
            help='Số lượng user muốn tạo (default: 10)'
        )

    def handle(self, *args, **options):
        total = options['total']
        created_users = []

        for i in range(total):
            username = f'testuser{i}'
            email = f'testuser{i}@example.com'
            user = Account.objects.create(
                username=username,
                email=email,
                uuid=uuid4(),
                is_active=True
            )
            user.set_password('123456')
            user.save()

            created_users.append(username)

        self.stdout.write(self.style.SUCCESS(f'✅ Tạo thành công {len(created_users)} users: {", ".join(created_users)}'))
