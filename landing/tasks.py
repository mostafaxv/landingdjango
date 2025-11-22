from celery import shared_task
from .models import PhoneNumber

@shared_task(bind=True, max_retries=5, default_retry_delay=10)
def store_phone_number(self, phone):
    try:
        PhoneNumber.objects.update_or_create(phone=phone)
    except Exception as e:
        raise self.retry(exc=e)