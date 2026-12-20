# LABORATORUL 11 - TASK 5
from django import template
from django.core.cache import cache
from django.utils import timezone
from datetime import timedelta
from django.utils.html import format_html
from ..models import Produs
# LABORATORUL 11 - TASK 6: import decimal
from decimal import Decimal
# LABORATORUL 11 - TASK 7: import
from django.conf import settings
from ..models import Vizualizare

# LABORATORUL 11 - TASK 5: inregistrare biblioteca
register = template.Library()


# LABORATORUL 11 - TASK 5: produsul zilei
@register.simple_tag
def produsul_zilei():

    # LABORATORUL 11 - TASK 5: preluare produs
    produs = cache.get("produsul_zilei")

    if produs is None:

        # LABORATORUL 11 - TASK 5: alegere aleatorie
        produs = Produs.objects.order_by("?").first()

        if produs is None:
            return ""

        # LABORATORUL 11 - TASK 5: calcul expirare
        acum = timezone.localtime()

        miezul_noptii = (acum + timedelta(days=1)).replace(
            hour=0,
            minute=0,
            second=0,
            microsecond=0
        )

        durata = miezul_noptii.timestamp() - acum.timestamp()

        # LABORATORUL 11 - TASK 5: memorare produs
        if not cache.add("produsul_zilei", produs, durata):
            produs = cache.get("produsul_zilei", produs)

    # LABORATORUL 11 - TASK 5: afisare banner
    return format_html(
        '<div class="produsul-zilei">Produsul zilei: {}</div>',
        produs.nume
    )

# LABORATORUL 11 - TASK 6: conversie pret
@register.simple_block_tag
def pret_euro(content):

    # LABORATORUL 11 - TASK 6: curs valutar
    curs = 5

    # LABORATORUL 11 - TASK 6: calcul pret
    ron = Decimal(content.split()[1].replace(",", "."))
    euro = ron / curs

    # LABORATORUL 11 - TASK 6: afisare pret
    return format_html(
        'Pret: <span class="pret-ron">{} RON</span>'
        '<span class="pret-euro"> ({} EUR)</span>',
        f"{ron:.2f}".replace(".", ","),
        f"{euro:.2f}".replace(".", ",")
    )

# LABORATORUL 11 - TASK 7: produse vizualizate
@register.inclusion_tag("website_magazin/ultimele_produse.html")
def ultimele_produse(utilizator):

    # LABORATORUL 11 - TASK 7: verificare autentificare
    if not utilizator.is_authenticated:
        return {}

    # LABORATORUL 11 - TASK 7: selectare vizualizari
    vizualizari = Vizualizare.objects.filter(
        utilizator=utilizator,
        data_vizualizarii__date=timezone.localdate()
    ).order_by("-data_vizualizarii")[:settings.VIZ_PROD]

    return {"vizualizari": vizualizari}
