from django.apps import AppConfig


class WebsiteMagazinConfig(AppConfig):
    name = 'website_magazin'

    # LABORATORUL 11 - TASK 2, CERINTA 1: activare semnale
    def ready(self):

        # LABORATORUL 11 - TASK 2, CERINTA 1: import semnale
        from . import signals

        return super().ready()
