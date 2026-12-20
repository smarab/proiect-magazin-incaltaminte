# LABORATORUL 11 - TASK 2
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.utils import timezone
from .models import DetaliuComanda, Nota
from .tasks import luna_urmatoare


# LABORATORUL 11 - TASK 2, CERINTA 1: semnal cumparare
@receiver(post_save, sender=DetaliuComanda)
def programeaza_feedback(sender, instance, created, **kwargs):

    if not created:
        return

    utilizator = instance.comanda.utilizator
    produs = instance.produs

    # LABORATORUL 11 - TASK 2, CERINTA 6: verificare nota
    if Nota.objects.filter(
        utilizator=utilizator,
        produs=produs
    ).exists():
        return

    # LABORATORUL 11 - TASK 2, CERINTA 1: programare lunara
    achizitie = timezone.localtime(
        instance.comanda.data_inregistrare
    )

    DetaliuComanda.objects.filter(pk=instance.pk).update(
        data_feedback=luna_urmatoare(achizitie, achizitie)
    )
