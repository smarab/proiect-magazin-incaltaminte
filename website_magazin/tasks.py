
# LABORATORUL 9 - TASK 3, CERINTA 1
import logging
from datetime import timedelta
from django.conf import settings
from django.utils import timezone
from .models import Utilizator
# LABORATORUL 9 - TASK 3, CERINTA 2 - import trimitere email
from django.core.mail import send_mail
# LABORATORUL 9 - TASK 3, CERINTA 2 - import model produs
from .models import Produs
# LABORATORUL 9 - TASK 3, CERINTA 3.B - import obiect Q
from django.db.models import Q
# LABORATORUL 9 - TASK 4
from .models import Accesare
import json
from zipfile import ZipFile, ZIP_DEFLATED

# LABORATORUL 9 - TASK 3, CERINTA 1 - initializare logger
logger_info = logging.getLogger("website_magazin.info")

# LABORATORUL 9 - TASK 3, CERINTA 1 - stergere utilizatori neconfirmati
def sterge_utilizatori_neconfirmati():

    limita = timezone.now() - timedelta(
        minutes=settings.VECHIME_UTILIZATORI_NECONFIRMATI
    )

    utilizatori = Utilizator.objects.filter(
        date_joined__lt=limita,
        email_confirmat=False,
        is_superuser=False
    )

    for utilizator in utilizatori:
        username = utilizator.username
        utilizator.delete()

        logger_info.info(
            "Utilizator neconfirmat sters: %s",
            username
        )


# LABORATORUL 9 - TASK 3, CERINTA 2 - newsletter automat
def trimite_newsletter():

    limita = timezone.now() - timedelta(
        minutes=settings.VECHIME_UTILIZATORI_NEWSLETTER
    )

    utilizatori = Utilizator.objects.filter(
        date_joined__lt=limita
    ).exclude(email="")

    for utilizator in utilizatori:

        produse = Produs.objects.order_by("?")[
            :settings.NUMAR_PRODUSE_NEWSLETTER
        ]

        subiect = (
            "Newsletter KomfortSchuhe - "
            f"{timezone.localdate().strftime('%d.%m.%Y')}"
        )

        mesaj = (
            f"Salut, {utilizator.username}!\n\n"
            "Iti recomandam urmatoarele produse KomfortSchuhe:\n\n"
        )

        for produs in produse:
            mesaj += f"- {produs.nume}: {produs.pret} lei\n"

        mesaj += "\nEchipa KomfortSchuhe"

        send_mail(
            subiect,
            mesaj,
            settings.DEFAULT_FROM_EMAIL,
            [utilizator.email]
        )


# LABORATORUL 9 - TASK 3, CERINTA 3.A - verificare stoc redus
def verifica_stoc_redus():

    produse = Produs.objects.filter(
        stoc__lt=settings.STOC_MIN
    )

    for produs in produse:
        logger_info.info(
            "Produs cu stoc redus: %s, stoc: %s",
            produs.nume,
            produs.stoc
        )


# LABORATORUL 9 - TASK 3, CERINTA 3.B - raport imagini lipsa
def raport_produse_fara_imagine():

    produse = Produs.objects.filter(
        Q(imagine="") | Q(imagine__isnull=True)
    )

    nume_produse = list(
        produse.values_list("nume", flat=True)
    )

    logger_info.info(
        "Raport produse fara imagine: %s",
        ", ".join(nume_produse) or "Niciun produs"
    )


# LABORATORUL 9 - TASK 4 - arhivare accesari vechi
def arhiveaza_accesari():

    # LABORATORUL 9 - TASK 4 - selectare accesari vechi
    limita = timezone.now() - timedelta(
        days=settings.VECHIME_ACCESARI
    )

    accesari = list(
        Accesare.objects.filter(
            data__lt=limita
        ).order_by("id").values()
    )

    if not accesari:
        return

    # LABORATORUL 9 - TASK 4 - conversie format json
    for accesare in accesari:
        accesare["data"] = accesare["data"].isoformat()

    continut_json = json.dumps(
        accesari,
        ensure_ascii=False,
        indent=4
    )

    # LABORATORUL 9 - TASK 4 - creare director arhive
    director = settings.DIRECTOR_ARHIVE_ACCESARI
    director.mkdir(parents=True, exist_ok=True)

    # LABORATORUL 9 - TASK 4 - identificare arhiva curenta
    numar_arhiva = 1

    while (director / f"accesari_{numar_arhiva + 1}.zip").exists():
        numar_arhiva += 1

    cale_arhiva = director / f"accesari_{numar_arhiva}.zip"

    # LABORATORUL 9 - TASK 4 - denumire fisier json
    nume_json = (
        f"accesari_{timezone.now().strftime('%Y%m%d_%H%M%S_%f')}.json"
    )

    # LABORATORUL 9 - TASK 4 - adaugare in arhiva
    with ZipFile(cale_arhiva, "a", compression=ZIP_DEFLATED) as arhiva:
        arhiva.writestr(nume_json, continut_json)

    # LABORATORUL 9 - TASK 4 - stergere accesari arhivate
    iduri = [accesare["id"] for accesare in accesari]

    Accesare.objects.filter(id__in=iduri).delete()

    # LABORATORUL 9 - TASK 4 - verificare dimensiune arhiva
    if cale_arhiva.stat().st_size > settings.DIMENSIUNE_MAXIMA_ARHIVA:

        cale_arhiva_noua = director / f"accesari_{numar_arhiva + 1}.zip"

        with ZipFile(cale_arhiva_noua, "w", compression=ZIP_DEFLATED):
            pass

# LABORATORUL 9 - TASK 5 - CERINTELE 7, 9, 10: notificare profil incomplet
def verifica_profiluri_incomplete():

    acum = timezone.now()
    limita = acum - timedelta(days=settings.NZL)

    utilizatori = Utilizator.objects.filter(
        Q(profil__telefon="") |
        Q(profil__telefon__isnull=True) |
        Q(profil__strada="") |
        Q(profil__strada__isnull=True)
    ).filter(
        Q(ultima_notificare_profil__lte=limita) |
        Q(ultima_notificare_profil__isnull=True, date_joined__lte=limita)
    )

    utilizatori.update(
        notificare_profil=True,
        ultima_notificare_profil=acum
    )