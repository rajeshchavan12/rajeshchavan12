from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import TestReport, Bill

@receiver(post_save, sender=TestReport)
def create_bill_for_test_report(sender, instance, created, **kwargs):
    if created:
        Bill.objects.create(
            patient=instance.patient,
            test_report=instance,
            amount=instance.test.price
        )
