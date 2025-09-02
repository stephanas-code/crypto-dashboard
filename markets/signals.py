from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Bitcoin, Ethereum, Bitcoin_Cash, Litecoin, Bank_Deposit
from .views import log_deposit  # if you put log_deposit there

@receiver(post_save, sender=Bitcoin)
@receiver(post_save, sender=Ethereum)
@receiver(post_save, sender=Bitcoin_Cash)
@receiver(post_save, sender=Litecoin)
@receiver(post_save, sender=Bank_Deposit)
def log_deposit_on_save(sender, instance, created, **kwargs):
    if created:
        log_deposit(instance)
