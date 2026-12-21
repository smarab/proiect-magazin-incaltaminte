# LABORATORUL 9 - TASK 5 - CERINTA 8: import messages
from django.contrib import messages
# LABORATORUL 11 - TASK 3: import procesor debug
from django.template.context_processors import debug
# LABORATORUL 12 - ASPECT: import re
import re
# LABORATORUL 12 - ASPECT: import timezone
from django.utils import timezone
# LABORATORUL 12 - ASPECT: import accesare
from .models import Accesare

# LABORATORUL 12 - ASPECT: pornire server
pornire_server = timezone.now()


# LABORATORUL 1 - CERINTA 8: Middleware pentru obtinerea IP-ului
class Middleware:

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        str_lista_ip = request.META.get("HTTP_X_FORWARDED_FOR")

        if str_lista_ip:
            request.ip_client = str_lista_ip.split(",")[-1].strip()
        else:
            request.ip_client = request.META.get("REMOTE_ADDR")

        # LABORATORUL 9 - TASK 5 - CERINTA 8: afisare unica notificare
        if request.user.is_authenticated and request.user.notificare_profil:
            messages.warning(
                request,
                "Va rugam sa completati datele lipsa din profil: telefon si/sau strada."
            )

            request.user.notificare_profil = False
            request.user.save(update_fields=["notificare_profil"])

        # response = self.get_response(request)
        # return response

        # LABORATORUL 11 - TASK 3: preluare comenzi
        request.comenzi_sql = debug(request).get("sql_queries")

        # LABORATORUL 12 - ASPECT: inregistrare accesari
        if request.path.startswith(("/aplicatie/", "/en/aplicatie/")):
            request.pornire_server = pornire_server
            url = request.build_absolute_uri()

            # LABORATORUL 12 - ASPECT: ascundere coduri
            if request.path.startswith(("/aplicatie/confirma_mail/", "/aplicatie/deblocheaza_cont/")):
                url = request.build_absolute_uri(request.path.rstrip("/").rsplit("/", 1)[0] + "/")

            request.accesare = Accesare.objects.create(
                url=url,
                ip_client=request.ip_client,
                # parametri=request.GET.dict()
                # LABORATORUL 12 - ASPECT: parametri repetati
                parametri=dict(request.GET.lists())
            )

        response = self.get_response(request)

        # LABORATORUL 11 - TASK 3: salvare comenzi
        if hasattr(request, "accesare") and request.comenzi_sql:
            # request.accesare.comenzi_sql = list(request.comenzi_sql())
            # LABORATORUL 12 - ASPECT: protejare date cont
            request.accesare.comenzi_sql = []
            for comanda in request.comenzi_sql():
                comanda = comanda.copy()
                if "website_magazin_utilizator" in comanda["sql"] or "django_session" in comanda["sql"]:
                    comanda["sql"] = re.sub(r"'[^']*'", "'***'", comanda["sql"])
                request.accesare.comenzi_sql.append(comanda)
            request.accesare.save(update_fields=["comenzi_sql"])

        return response
