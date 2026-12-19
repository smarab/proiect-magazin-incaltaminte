
# LABORATORUL 9 - TASK 2, CERINTA 1 - import clasa sitemap
from django.contrib.sitemaps import Sitemap

# LABORATORUL 9 - TASK 2, CERINTA 1 - import functie reverse
from django.urls import reverse


# LABORATORUL 9 - TASK 2, CERINTA 1 - pagini statice
class VederiStaticeSitemap(Sitemap):

    changefreq = "monthly"
    priority = 0.5

    # LABORATORUL 9 - TASK 2, CERINTA 1 - nume pagini publice
    def items(self):
        return [
            "index",
            "istoric",
            "despre",
            "produse",
            "contact",
            "ghid_marimi",
            "livrare_retururi",
        ]

    # LABORATORUL 9 - TASK 2, CERINTA 1 - url pagini statice
    def location(self, item):
        return reverse(item)
