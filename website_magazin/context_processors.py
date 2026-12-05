from django.conf import settings
# LABORATORUL 4 - TASK QUERYSETS, CERINTA 8: Importarea modelelor pentru meniul de categorii
from .models import Categorie, Produs
from datetime import datetime

# LABORATORUL 2 - TASK 2, CERINTA 6: Context processor pentru datele firmei si copyright
def date_firma(request):
    # LABORATORUL 4 - TASK QUERYSETS, CERINTA 8: Selectarea categoriilor care au produse asociate
    categorii_meniu = []
    for categorie in Categorie.objects.all():
        if Produs.objects.filter(categorie=categorie).exists():
            categorii_meniu.append(categorie)

    return {
        "date_firma": settings.DATE_FIRMA,
        "ip_client": request.ip_client,
        "copyright": f"© {datetime.now().year} {settings.DATE_FIRMA['nume']}. Toate drepturile rezervate.",
        # LABORATORUL 4 - TASK QUERYSETS, CERINTA 8: Transmiterea categoriilor catre meniul site-ului
        "categorii_meniu": categorii_meniu,
    }