from django.conf import settings
# LABORATORUL 4 - TASK QUERYSETS, CERINTA 8: Importarea modelelor pentru meniul de categorii
from .models import Categorie, Produs
from datetime import datetime
# LABORATORUL 11 - TASK 4: import json
import json
from django.utils import timezone

# LABORATORUL 2 - TASK 2, CERINTA 6: Context processor pentru datele firmei si copyright
def date_firma(request):
    # # LABORATORUL 4 - TASK QUERYSETS, CERINTA 8: Selectarea categoriilor care au produse asociate
    # categorii_meniu = []
    # for categorie in Categorie.objects.all():
    #     if Produs.objects.filter(categorie=categorie).exists():
    #         categorii_meniu.append(categorie)

    # LABORATORUL 11 - TASK 1, CERINTA 1: selectare categorii
    categorii_meniu = Categorie.objects.filter(produse__isnull=False).distinct()

    return {
        "date_firma": settings.DATE_FIRMA,
        "ip_client": request.ip_client,
        "copyright": f"© {datetime.now().year} {settings.DATE_FIRMA['nume']}. Toate drepturile rezervate.",
        # LABORATORUL 4 - TASK QUERYSETS, CERINTA 8: Transmiterea categoriilor catre meniul site-ului
        "categorii_meniu": categorii_meniu,
    }

# LABORATORUL 11 - TASK 4: program clienti
def program_clienti(request):

    # LABORATORUL 11 - TASK 4: citire program
    with open(settings.BASE_DIR / "website_magazin" / "program.json", encoding="utf-8") as f:
        program = json.load(f)

    # LABORATORUL 11 - TASK 4: interval curent
    acum = timezone.localtime()
    interval = program[acum.weekday()]
    ora = acum.strftime("%H:%M")

    # LABORATORUL 11 - TASK 4: verificare disponibilitate
    if interval and interval[0] <= ora < interval[1]:
        return {"ora_inchidere": interval[1]}

    return {"ora_inchidere": None}
