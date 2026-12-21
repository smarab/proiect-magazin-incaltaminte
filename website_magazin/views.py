from django.shortcuts import render
# LABORATORUL 1 - CERINTA 2, 3: Raspunsuri HTTP
from django.http import HttpResponseForbidden, HttpResponse # forbidden adaugat la LABORATOR 8 - TASK 1
# LABORATORUL 1 - CERINTA 3, 4: Data si ora     # LABORATOR 7 - TASK 1 - CERINTA 10 - import timedelta
from datetime import datetime, timedelta
# LABORATORUL 1 - CERINTA 6: Parsare URL
# from urllib.parse import urlparse
# LABORATORUL 4 - TASK QUERYSETS, CERINTA 1: Importarea modelului Produs
from .models import Produs
# LABORATORUL 4 - TASK QUERYSETS, CERINTA 4: Accesarea setarilor proiectului
from django.conf import settings
# LABORATORUL 4 - TASK QUERYSETS, CERINTA 6: Importarea clasei pentru paginare si a exceptiilor
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
# LABORATORUL 4 - TASK QUERYSETS, CERINTA 7: Importarea modelului Categorie
from .models import Categorie
# LABORATOR 5 - TASK 1 - import framework mesaje
from django.contrib import messages
# LABORATORUL 5 - TASK 2, CERINTA 1: import formular filtrare & conditii
from .forms import FiltrareProduseForm
from django.db.models import Q
# LABORATORUL 5 - TASK 2, CERINTA 9: import widgeturi
from django import forms
# LABORATORUL 5 - TASK 3, CERINTA 1: import formular contact
from .forms import ContactForm
# LABORATOR 7 - TASK 2 - CERINTA 7: import formular promotii
from .forms import PromotieForm
# LABORATORUL 5 - TASK 3, CERINTA 1.G: import tipuri mesaje
from .models import TipMesaj
# LABORATORUL 5 - TASK 3, CERINTA 1.M: generare cod
import random
# LABORATORUL 5 - TASK 3, CERINTA 4.a: import calcul varsta
from .forms import calculeaza_varsta
# LABORATORUL 5 - TASK 3, CERINTA 4.b: expresii regulate & conversie html
import re
from html import escape
# LABORATORUL 5 - TASK 3, CERINTA 4.d: import prag minim
from .forms import minim_zile_pentru_tip
# LABORATORUL 5 - TASK 3, CERINTA 5.a: operatii foldere & import dept
import os
from .models import Departament
# LABORATORUL 5 - TASK 3, CERINTA 5.b: import json
import json
# LABORATORUL 5 - TASK 3, CERINTA 5.c: generare timestamp
import time
# LABORATORUL 5 - TASK 4, CERINTA 10: import formular produs & redirect
from .forms import AdaugareProdusForm
from django.shortcuts import redirect
# LABORATORUL 6 - TASK 2 - CERINTA 3: import formular inregistrare
from .forms import InregistrareForm
# LABORATORUL 6 - TASK 2, CERINTA 4, 5: import autentificare, logout & formular login, sesiune
from django.contrib.auth import login, logout,  update_session_auth_hash
from .forms import AutentificareForm
# LABORATORUL 6 - TASK 2, CERINTA 5: import modificare date
from .forms import ModificareDateForm
# LABORATORUL 6 - TASK 2, CERINTA 5: import profil
from .models import Profil
# LABORATORUL 6 - TASK 2, CERINTA 5: import formular parola
from django.contrib.auth.forms import PasswordChangeForm
# LABORATORUL 7 - TASK 1 - CERINTA 5 - import utilizator
from .models import Utilizator
# LABORATOR 7 - TASK 2 - CERINTA 2: import model vizualizare
from .models import Vizualizare
# LABORATOR 7 - TASK 2 - CERINTA 8: import model promotie
from .models import Promotie
# LABORATOR 7 - TASK 3 - CERINTA 1.3: import model incercari
from .models import IncercareAutentificare
# LABORATOR 7 - TASK 1 - importuri, trimitere mail, TASK 3 - CERINTA 1.1: notificare administratori
from django.core.mail import EmailMultiAlternatives, mail_admins
from django.template.loader import render_to_string
from django.urls import reverse
from email.mime.image import MIMEImage
# LABORATOR 7 - TASK 2 - CERINTA 9: import trimitere multipla
from django.core.mail import send_mass_mail
# LABORATOR 7 - TASK 1 - CERINTA 10 - import data generare
from django.utils import timezone
# LABORATOR 7 - TASK 4
import logging
# LABORATORUL 8, TASK 3, CERINTA 1 - import permisiune & import tip continut
from django.contrib.auth.models import Permission
from django.contrib.contenttypes.models import ContentType
# LABORATORUL 9 - TASK 4 - import model accesare
from .models import Accesare
# LABORATORUL 9 - TASK 5, CERINTA 6 - formatare mesaj html
from django.utils.safestring import mark_safe
# LABORATORUL 10 - TASK 3, CERINTA 2: import modele comanda & tranzactie
from .models import Comanda, DetaliuComanda
from django.db import transaction
# LABORATORUL 10 - TASK 3, CERINTA 3: import generator pdf
from weasyprint import HTML
# LABORATORUL 11 - TASK 1, CERINTELE 2-3
from django.core.cache import cache
from django.views.decorators.cache import cache_page
from django.views.decorators.vary import vary_on_cookie
# LABORATORUL 11 - TASK 2, CERINTA 5: import nota
from .models import Nota
# LABORATORUL 11 - TASK 4: import program
from .context_processors import program_clienti
# LABORATORUL 11 - TASK 8
from django.utils.translation import gettext
from .models import Brand


# LABORATOR 7 - TASK 4 - CERINTA 2: definire logger-e
logger_debug = logging.getLogger('website_magazin.debug')
logger_info = logging.getLogger('website_magazin.info')
logger_warning = logging.getLogger('website_magazin.warning')
logger_error = logging.getLogger('website_magazin.error')
logger_critical = logging.getLogger('website_magazin.critical')


# # LABORATORUL 1 - CERINTA 7: Liste mutate din cerinta 3
# zile = ["Luni", "Marti", "Miercuri", "Joi", "Vineri", "Sambata", "Duminica"]
# luni = ["Ianuarie", "Februarie", "Martie", "Aprilie", "Mai", "Iunie", "Iulie", "August", "Septembrie", "Octombrie", "Noiembrie", "Decembrie"]

# # LABORATORUL 2 - TASK 1, CERINTA 1: Lista pentru memorarea accesarilor
# accesari = []

# # LABORATORUL 1 - CERINTA 4: Clasa Accesare
# class Accesare:
#     id_curent = 0

#     def __init__(self, url, ip_client, parametri=None):

#         Accesare.id_curent += 1
#         self.id = Accesare.id_curent

#         self.url = url
#         self.ip_client = ip_client

#         if parametri is None:
#             parametri = {}

#         self.parametri = parametri
#         self.data = datetime.now()

#     # LABORATORUL 1 - CERINTA 5: Lista parametrilor
#     def lista_parametri(self):
#         return list(self.parametri.items())

#     #LABORATORUL 1 - CERINTA 6: URL complet
#     def string_url(self):
#         return self.url
#     # LABORATORUL 1 - CERINTA 6: Pagina accesata
#     def pagina(self):
#         return urlparse(self.url).path

#     # LABORATORUL 1 - CERINTA 7: Calculare data accesarii

#     # LABORATORUL 1 - CERINTA 7: Varianta initiala
#     # def calculeaza_data(self, format="%A, %d %B %Y"):
#     #     nume_zi = zile[self.data.weekday()]
#     #     zi = self.data.day
#     #     nume_luna = luni[self.data.month-1]
#     #
#     #     format = format.replace("%A", nume_zi)
#     #     format = format.replace("%B", nume_luna)
#     #     format = format.replace("%d", str(zi))
#     #
#     #     return self.data.strftime(format)

#     # LABORATORUL 1 - CERINTA 10: Varianta noua
#     def calculeaza_data(self, format="%A, %d %B %Y", tip=""):
#         nume_zi = zile[self.data.weekday()]
#         zi = self.data.day
#         nume_luna = luni[self.data.month-1]

#         if tip == "zi":
#             format_data = "%d %B %Y"
#         else:
#             format_data = format

#         format_data = format_data.replace("%A", nume_zi)
#         format_data = format_data.replace("%B", nume_luna)
#         format_data = format_data.replace("%d", str(zi))

#         data_formatata = self.data.strftime(format_data)
#         ora_formatata = self.data.strftime("%H:%M:%S")

#         if tip == "zi":
#             return f"<p>{data_formatata}</p>"
#         elif tip == "timp":
#             return f"<p>{ora_formatata}</p>"
#         else:
#             return f"<p>{data_formatata} - Ora: {ora_formatata}</p>"

#     # LABORATORUL 1 - CERINTA 9: Afisarea datelor unei accesari
#     def __str__(self):
#         return f"id: {self.id}\nip_client: {self.ip_client}\nstring_url: {self.string_url()}\npagina: {self.pagina()}\ncalculeaza_data: {self.calculeaza_data()}\nlista_parametri: {self.lista_parametri()}"

# LABORATORUL 1 - CERINTA 2: Pagina principala
def index(request):
    # LABORATORUL 1 - CERINTA 4: Crearea accesarilor
    # url = request.build_absolute_uri() # LABORATORUL 1 - CERINTA 6: Obtinere URL absolut

    # LABORATORUL 1 - CERINTA 4: Varianta initiala
    # ip_client = request.META.get("REMOTE_ADDR")
    # LABORATORUL 1 - CERINTA 8: Obtinere IP prin middleware
    # ip_client = request.ip_client

    # parametri = request.GET.dict()

    # LABORATORUL 9 - TASK 4 - salvare accesare persistenta
    # LABORATORUL 11 - TASK 3: asociere accesare
    # accesare = request.accesare = Accesare.objects.create(
    #     url=url,
    #     ip_client=ip_client,
    #     parametri=parametri
    # )

    # LABORATORUL 12 - ASPECT: accesare din middleware
    accesare = request.accesare

    # LABORATORUL 1 - CERINTA 9: Afisarea accesarii in consola
    print(accesare)

    return render(request, "website_magazin/index.html")


# LABORATORUL 1 - CERINTA 3: Data si ora
def info(request):

    # LABORATORUL 1 - CERINTA 4: Crearea accesarilor
    # url = request.build_absolute_uri() # LABORATORUL 1 - CERINTA 6: Obtinere URL absolut

    # LABORATORUL 1 - CERINTA 4: Varianta initiala
    # ip_client = request.META.get("REMOTE_ADDR")
    # LABORATORUL 1 - CERINTA 8: Obtinere IP prin middleware
    # ip_client = request.ip_client

    # parametri = request.GET.dict()

    # LABORATORUL 9 - TASK 4 - salvare accesare persistenta
    # LABORATORUL 11 - TASK 3: asociere accesare
    # accesare = request.accesare = Accesare.objects.create(
    #     url=url,
    #     ip_client=ip_client,
    #     parametri=parametri
    # )

    # LABORATORUL 12 - ASPECT: accesare din middleware
    accesare = request.accesare

    # LABORATORUL 1 - CERINTA 9: Afisarea accesarii in consola
    print(accesare)

    # LABORATORUL 8, TASK 2, CERINTA 4 - verificare grup
    if not request.user.is_authenticated or not request.user.groups.filter(name="Administratori_site").exists():

        # LABORATORUL 8, TASK 2, CERINTA 4 - contorizare sesiune
        numar_403 = request.session.get("numar_403", 0) + 1
        request.session["numar_403"] = numar_403

        return HttpResponseForbidden(
            render(
                request,
                "website_magazin/403.html",
                {
                    "titlu": "Eroare acces pagina",
                    "mesaj_personalizat": "Nu ai voie sa accesezi aceasta pagina.",
                    "numar_403": numar_403,
                    "N_MAX_403": settings.N_MAX_403,
                }
            )
        )

    # LABORATORUL 1 - CERINTA 10: Preluare parametru data
    data = request.GET.get("data", "")

    # LABORATORUL 1 - CERINTA 3: Varianta initiala
    # data_curenta = datetime.now()
    # numar_zi = data_curenta.weekday()
    # nume_zi = zile[numar_zi]
    # nume_luna = luni[data_curenta.month-1]

    # LABORATORUL 1 - CERINTA 7: Folosirea metodei calculeaza_data()
    # LABORATORUL 1 - CERINTA 7: Varianta initiala
    # data_afisata = accesare.calculeaza_data()

    # LABORATORUL 1 - CERINTA 10: Transmiterea parametrului data
    data_afisata = accesare.calculeaza_data(tip=data)

    # LABORATORUL 1 - CERINTA 3: Varianta initiala din HttpResponse
    # <p>{nume_zi}, {data_curenta.day} {nume_luna} {data_curenta.year} - Ora: {data_curenta.hour:02d}:{data_curenta.minute:02d}:{data_curenta.second:02d}</p>

    # LABORATORUL 1 - CERINTA 7: Varianta veche din HttpResponse
    # <p>{data_afisata} - Ora: {accesare.data.hour:02d}:{accesare.data.minute:02d}:{accesare.data.second:02d}</p>

    # return HttpResponse(f"""
    #     <html>
    #         <head>
    #             <title>Informatii despre server</title>
    #         </head>
    #         <body>
    #             <h1>Informatii despre server</h1>
    #             <h2>Data si ora</h2>
    #             <!-- LABORATORUL 1 - CERINTA 10: Varianta noua -->
    #             {data_afisata}
    #         </body>
    #     </html>
    # """)

    # LABORATORUL 2 - TASK 2, CERINTA 6: Afisarea paginii info cu footer comun
    return render(request, "website_magazin/info.html", {
        "data_afisata": data_afisata
    })

# LABORATORUL 2 - TASK 1, CERINTA 1: Jurnalul accesarilor si filtrarea dupa ultimele
def log(request):

    # LABORATORUL 2 - TASK 1, CERINTA 1: inregistrare accesare
    # url = request.build_absolute_uri()

    # parametri = request.GET.dict()
    # ip_client = request.ip_client

    # LABORATORUL 9 - TASK 4 - salvare accesare persistenta
    # LABORATORUL 11 - TASK 3: asociere accesare
    # accesare = request.accesare = Accesare.objects.create(
    #     url=url,
    #     ip_client=ip_client,
    #     parametri=parametri
    # )

    # LABORATORUL 8, TASK 2, CERINTA 4 - verificare grup
    if not request.user.is_authenticated or not request.user.groups.filter(name="Administratori_site").exists():

        # LABORATORUL 8, TASK 2, CERINTA 4 - contorizare sesiune
        numar_403 = request.session.get("numar_403", 0) + 1
        request.session["numar_403"] = numar_403

        return HttpResponseForbidden(
            render(
                request,
                "website_magazin/403.html",
                {
                    "titlu": "Eroare acces pagina",
                    "mesaj_personalizat": "Nu ai voie sa accesezi aceasta pagina.",
                    "numar_403": numar_403,
                    "N_MAX_403": settings.N_MAX_403,
                }
            )
        )

    continut = ""
    ultimele = request.GET.get("ultimele", "")

    try:
        if "ultimele" in request.GET:
            ultimele = int(ultimele)
    # except ValueError:
    #     # return HttpResponse("Parametrul ultimele trebuie sa fie un numar intreg")
    #     # LABORATORUL 2 - TASK 2, CERINTA 6: Afisarea erorii pentru ultimele nenumeric cu footer comun
    #     return render(request, "website_magazin/log.html", {
    #         "continut": "Parametrul ultimele trebuie sa fie un numar intreg"
    #     })
    except ValueError:
        # LABORATOR 5 - TASK 1 - parametru nenumeric
        messages.error(request, "Parametrul ultimele trebuie sa fie un numar intreg")
        return render(request, "website_magazin/log.html", {
            "continut": ""
        })

    # if ultimele != "" and ultimele < 0:
    #     # return HttpResponse("Numarul de accesari nu poate fi negativ")
    #     # LABORATORUL 2 - TASK 2, CERINTA 6: Afisarea erorii pentru ultimele negativ cu footer comun
    #     return render(request, "website_magazin/log.html", {
    #         "continut": "Numarul de accesari nu poate fi negativ"
    #     })

    if ultimele != "" and ultimele < 0:
        # LABORATOR 5 - TASK 1 - numar accesari negativ
        messages.error(request, "Numarul de accesari nu poate fi negativ")
        return render(request, "website_magazin/log.html", {
            "continut": ""
        })

    # LABORATORUL 9 - TASK 4 - preluare accesari persistente
    accesari = list(Accesare.objects.order_by("id"))

    accesari_de_afisat = accesari

    # LABORATORUL 2 - TASK 1, CERINTA 2: Numarul accesarilor si filtrarea dupa ID-uri
    iduri = request.GET.getlist("iduri")
    dubluri = request.GET.get("dubluri", "false")

    if "iduri" in request.GET:
        lista_iduri = []

        for grup in iduri:
            for id_accesare in grup.split(","):
                try:
                    id_accesare = int(id_accesare)
                except ValueError:
                    # return HttpResponse("Parametrul iduri trebuie sa contina doar numere intregi")
                    # LABORATORUL 2 - TASK 2, CERINTA 6: Afisarea erorii pentru iduri nenumeric cu footer comun
                    return render(request, "website_magazin/log.html", {
                        "continut": "Parametrul iduri trebuie sa contina doar numere intregi"
                    })

                if id_accesare not in lista_iduri or dubluri == "true":
                    lista_iduri.append(id_accesare)

        accesari_selectate = []

        for id_cautat in lista_iduri:
            for accesare in accesari:
                if id_cautat == accesare.id:
                    accesari_selectate.append(accesare)
                    break

        accesari_de_afisat = accesari_selectate

    numar_disponibile = len(accesari_de_afisat)

    if ultimele != "":
        if ultimele == 0:
            accesari_de_afisat = []
        else:
            accesari_de_afisat = accesari_de_afisat[-ultimele:]

    # LABORATOR 5 - TASK 1 - numar accesari selectate
    messages.debug(request, f"Numar accesari selectate: {len(accesari_de_afisat)}")
    #  lipsa accesari
    if not accesari_de_afisat:
        messages.info(request, "Nu exista accesari care corespund parametrilor introdusi.")

    if "tabel" not in request.GET:
        for accesare in accesari_de_afisat:
            continut += str(accesare).replace("\n", "<br>") + "<hr>"

    if request.GET.get("accesari") == "nr":
        # continut += f"<section><h2>Numar total de accesari</h2><p>{len(accesari)}</p></section>"
        # LABORATORUL 12 - ASPECT: accesari curente
        total = Accesare.objects.filter(data__gte=request.pornire_server).count()
        continut += f"<section><h2>Numar total de accesari</h2><p>{total}</p></section>"

    # LABORATORUL 2 - TASK 1, CERINTA 3: Detaliile accesarilor si parametrii cererii
    if request.GET.get("accesari") == "detalii":
        continut += "<ul>"

        # for accesare in accesari:
        # LABORATORUL 12 - ASPECT: detalii filtrate
        for accesare in accesari_de_afisat:
            continut += f"<li>{accesare.calculeaza_data()}</li>"

        continut += "</ul>"

    continut += "<h2>Parametri</h2>"
    continut += f"<p>Numar parametri: {len(request.GET)}</p>"
    continut += f"<p>Nume parametri: {', '.join(request.GET.keys())}</p>"

    # LABORATORUL 2 - TASK 1, CERINTA 4: Afisarea accesarilor intr-un tabel HTML
    tabel = request.GET.get("tabel")

    if "tabel" in request.GET:
        # if tabel == "tot":
        #     coloane = ["id", "url", "ip_client", "parametri", "data"]
        # else:
        #     coloane = tabel.split(",")

        # LABORATORUL 11 - TASK 3: coloane accesare
        coloane = ["id", "url", "ip_client", "parametri", "data"]

        if tabel != "tot":
            coloane = [
                coloana for coloana in tabel.split(",")
                if coloana in coloane
            ]

        continut += "<table>"
        continut += "<tr>"

        for coloana in coloane:
            continut += f"<th>{coloana}</th>"

        continut += "</tr>"

        for accesare in accesari_de_afisat:
            continut += "<tr>"

            for coloana in coloane:
                continut += f"<td>{getattr(accesare, coloana)}</td>"

            continut += "</tr>"

        continut += "</table>"

    # LABORATORUL 2 - TASK 1, CERINTA 5: Pagina cea mai accesata si cea mai putin
    # numar_accesari = {
    # "/": 0,
    # "/info": 0,
    # "/log": 0,
    # "/istoric": 0,
    # "/despre": 0
    # }

    # LABORATORUL 12 - ASPECT: statistici accesari
    numar_accesari = {
        "/aplicatie/": 0,
        "/aplicatie/info": 0,
        "/aplicatie/log": 0,
        "/aplicatie/istoric": 0,
        "/aplicatie/despre": 0
    }

    for accesare in accesari:
        pagina = accesare.pagina()

        if pagina in numar_accesari:
            numar_accesari[pagina] += 1
        else:
            numar_accesari[pagina] = 1

    if numar_accesari:
        pagina_maxima = max(numar_accesari, key=numar_accesari.get)
        pagina_minima = min(numar_accesari, key=numar_accesari.get)

        continut += f"<p>Pagina cea mai accesata: {pagina_maxima}</p>"
        continut += f"<p>Pagina cea mai putin accesata: {pagina_minima}</p>"

    if ultimele != "" and ultimele > numar_disponibile:
        continut += f"Exista doar {numar_disponibile} accesari fata de {ultimele} accesari cerute"

    # # LABORATORUL 2 - TASK 2, CERINTA 6: Afisarea jurnalului cu footer comun
    # return render(request, "website_magazin/log.html", {
    #     "continut": continut

    # LABORATORUL 2 - TASK 2, CERINTA 6: Afisarea jurnalului cu footer comun
    context = {"continut": continut}

    # LABORATORUL 11 - TASK 3: verificare parametru
    if request.GET.get("sql") == "true" and request.comenzi_sql:

        total_sql = 0

        for accesare in accesari_de_afisat:

            # LABORATORUL 11 - TASK 3: accesare curenta
            if accesare.pk == request.accesare.pk:
                accesare.comenzi_sql = list(request.comenzi_sql())

            # LABORATORUL 11 - TASK 3: calcul total
            total_sql += len(accesare.comenzi_sql or [])

        # LABORATORUL 11 - TASK 3: transmitere rezultate
        context["accesari_sql"] = accesari_de_afisat
        context["total_sql"] = total_sql

    return render(request, "website_magazin/log.html", context)


# LABORATORUL 2 - TASK 1, CERINTA 5: Paginile istoric si despre
def istoric(request):
    # url = request.build_absolute_uri()
    # ip_client = request.ip_client
    # parametri = request.GET.dict()

    # LABORATORUL 9 - TASK 4 - salvare accesare persistenta
    # LABORATORUL 11 - TASK 3: asociere accesare
    # accesare = request.accesare = Accesare.objects.create(
    #     url=url,
    #     ip_client=ip_client,
    #     parametri=parametri
    # )

    # LABORATORUL 2 - TASK 2, CERINTA 6: Afisarea paginii istoric cu footer comun
    return render(request, "website_magazin/pagina.html", {
        "titlu": "Istoric KomfortSchuhe",
        "descriere": "KomfortSchuhe este un magazin online de incaltaminte sport, creat pentru a oferi modele confortabile pentru femei. Aceasta pagina va prezenta evolutia si povestea magazinului."
    })


def despre(request):
    # url = request.build_absolute_uri()
    # ip_client = request.ip_client
    # parametri = request.GET.dict()

    # LABORATORUL 9 - TASK 4 - salvare accesare persistenta
    # LABORATORUL 11 - TASK 3: asociere accesare
    # accesare = request.accesare = Accesare.objects.create(
    #     url=url,
    #     ip_client=ip_client,
    #     parametri=parametri
    # )

    # return HttpResponse("""
    #     <h1>Despre KomfortSchuhe</h1>
    #     <p>KomfortSchuhe este un magazin online specializat in incaltaminte sport
    #     pentru femei. Ne propunem sa oferim produse care imbina
    #     confortul, functionalitatea si stilul.</p>
    # """)

    # LABORATORUL 2 - TASK 2, CERINTA 6: Afisarea paginii despre cu footer comun
    # return render(request, "website_magazin/despre.html", {
    #     "titlu": "Despre KomfortSchuhe",
    #     "descriere": "KomfortSchuhe este un magazin online specializat in incaltaminte sport pentru femei. Ne propunem sa oferim produse care imbina confortul, functionalitatea si stilul."
    # })

    # LABORATORUL 11 - TASK 8: stabilire fus
    if request.LANGUAGE_CODE == "en":
        fus_orar = "Europe/London"
    else:
        fus_orar = "Europe/Bucharest"

    # LABORATORUL 11 - TASK 8: pagina multilingva
    return render(request, "website_magazin/despre.html", {
        "titlu": gettext("Despre KomfortSchuhe"),
        "descriere": gettext(
            "KomfortSchuhe este un magazin online specializat in incaltaminte sport pentru femei. Ne propunem sa oferim produse care imbina confortul, functionalitatea si stilul."
        ),
        "branduri": Brand.objects.all(),
        "fus_orar": fus_orar
    })



# LABORATORUL 2 - TASK 1, CERINTA 5: Afisarea detaliilor unei accesari dupa ID
def detalii_accesare(request, id):
    # url = request.build_absolute_uri()
    # ip_client = request.ip_client
    # parametri = request.GET.dict()

    # LABORATORUL 9 - TASK 4 - salvare accesare persistenta
    # LABORATORUL 11 - TASK 3: asociere accesare
    # accesare = request.accesare = Accesare.objects.create(
    #     url=url,
    #     ip_client=ip_client,
    #     parametri=parametri
    # )

    id = int(id)

    # LABORATORUL 2 - TASK 2, CERINTA 6: Afisarea detaliilor cu footer comun
    # for accesare in accesari:
    #     if accesare.id == id:
    #         return render(request, "website_magazin/accesare.html", {
    #             "accesare": accesare
    #         })

    # for accesare in accesari:
    #     if accesare.id == id:
    #         # LABORATOR 5 - TASK 1 - accesare gasita
    #         messages.success(request, f"Accesarea cu ID-ul {id} a fost gasita.")
    #         return render(request, "website_magazin/accesare.html", {
    #             "accesare": accesare
    #         })


    # LABORATORUL 9 - TASK 4 - cautare accesare
    accesare = Accesare.objects.filter(id=id).first()

    if accesare is not None:
        # LABORATOR 5 - TASK 1 - accesare gasita
        messages.success(request, f"Accesarea cu ID-ul {id} a fost gasita.")
        return render(request, "website_magazin/accesare.html", {
            "accesare": accesare
        })

    return render(request, "website_magazin/pagina.html", {
        "titlu": "Accesare inexistenta",
        "descriere": "Accesarea nu exista"
    })

# LABORATORUL 2 - TASK 2, CERINTA 4: Pagini care vor fi implementate ulterior
def pagina_in_constructie(request):
    # url = request.build_absolute_uri()
    # ip_client = request.ip_client
    # parametri = request.GET.dict()

    # LABORATORUL 9 - TASK 4 - salvare accesare persistenta
    # LABORATORUL 11 - TASK 3: asociere accesare
    # accesare = request.accesare = Accesare.objects.create(
    #     url=url,
    #     ip_client=ip_client,
    #     parametri=parametri
    # )

    # # LABORATORUL 2 - TASK 2, CERINTA 6: Footer comun pentru paginile temporare
    # return render(request, "website_magazin/pagina.html", {
    #     "titlu": "Pagina in constructie",
    #     "descriere": "Pagina va fi implementata ulterior."
    # })
    # LABORATORUL 2 - TASK 2, CERINTA 10: Afisarea template-ului in_lucru.html
    return render(request, "website_magazin/in_lucru.html")

# # LABORATORUL 4 - TASK QUERYSETS, CERINTA 1: Afisarea tuturor produselor
# def produse(request):
# LABORATORUL 4 - TASK QUERYSETS, CERINTA 7: Reutilizarea functiei pentru paginile categoriilor
def produse(request, nume_categorie=None):
    # url = request.build_absolute_uri()
    # ip_client = request.ip_client
    # parametri = request.GET.dict()

    # LABORATORUL 9 - TASK 4 - salvare accesare persistenta
    # LABORATORUL 11 - TASK 3: asociere accesare
    # accesare = request.accesare = Accesare.objects.create(
    #     url=url,
    #     ip_client=ip_client,
    #     parametri=parametri
    # )

    # LABORATOR 7 - TASK 4 - DEBUG: parametri afisare produse
    logger_debug.debug(
        "Afisare lista produse: categorie=%s, parametri=%s",
        nume_categorie,
        request.GET.dict()
    )

    # LABORATORUL 4 - TASK QUERYSETS, CERINTA 3: Preluarea parametrilor de sortare
    sort = request.GET.get("sort")
    coloana = request.GET.get("coloana")

    # Validarea parametrilor
    coloane_permise = ["nume", "pret", "stoc", "data_adaugare"]
    if sort not in ["a", "d"]:
        sort = None
    if coloana not in coloane_permise:
        coloana = None

    lista_produse = Produs.objects.all()

    # # LABORATORUL 4 - TASK QUERYSETS, CERINTA 7: Identificarea categoriei si filtrarea produselor
    categorie = None
    if nume_categorie is not None:
        # categorie = Categorie.objects.get(nume=nume_categorie)
        # LABORATORUL 12 - ASPECT: verificare categorie
        categorie = Categorie.objects.filter(nume=nume_categorie).first()
        if categorie is None:
            return render(request, "website_magazin/pagina.html", {
                "titlu": "Categorie inexistenta",
                "descriere": "Categoria cautata nu exista."
            }, status=404)
        lista_produse = lista_produse.filter(categorie=categorie)


    # LABORATORUL 5 - TASK 2, CERINTA 1: preluare date formular
    date_formular = request.GET.copy()

    # LABORATORUL 11 - TASK 1, CERINTA 3: identificare sesiune
    if not request.session.session_key:
        request.session.create()

    cheie_paginare = f"produse_pe_pagina_{request.session.session_key}"

    # LABORATORUL 11 - TASK 1, CERINTA 3: preluare paginare
    produse_pe_pagina = cache.get(cheie_paginare, settings.PROD_PER_PAG)

    # LABORATORUL 5 - TASK 2, CERINTA 10: valori implicite
    # date_formular.setdefault("produse_pe_pagina", str(settings.PROD_PER_PAG))
    date_formular.setdefault("produse_pe_pagina", str(produse_pe_pagina))
    date_formular.setdefault("nr_coloane", "3")

    # LABORATORUL 5 - TASK 2, CERINTA 9: verificare categorie
    categorie_modificata = False

    if categorie is not None:
        if "categorie" in request.GET and request.GET.get("categorie") != str(categorie.pk):
            categorie_modificata = True
            messages.error(request, "Nu puteti modifica categoria paginii.")

        date_formular["categorie"] = str(categorie.pk)

    # LABORATORUL 5 - TASK 2, CERINTA 1: initializare formular
    formular = FiltrareProduseForm(date_formular)

    # LABORATORUL 5 - TASK 2, CERINTA 9: ascundere categorie
    if categorie is not None:
        formular.fields["categorie"].widget = forms.HiddenInput(
            attrs={"readonly": "readonly"}
        )

    # # LABORATORUL 5 - TASK 2, CERINTA 7, 8: afisare implicita
    # produse_pe_pagina = settings.PROD_PER_PAG
    # nr_coloane = 3

    # LABORATORUL 5 - TASK 2, CERINTA 8: afisare implicita
    nr_coloane = 3

    # LABORATORUL 5 - TASK 2, CERINTA 2, 5: validare formular
    if formular.is_valid() and not categorie_modificata:
        date = formular.cleaned_data

        # LABORATORUL 5 - TASK 2, CERINTA 2: filtre text
        if date["nume"]:
            lista_produse = lista_produse.filter(nume__icontains=date["nume"])
        if date["descriere"]:
            lista_produse = lista_produse.filter(descriere__icontains=date["descriere"])
        if date["culoare"]:
            lista_produse = lista_produse.filter(culoare__icontains=date["culoare"])
        # filtre numerice
        if date["id_produs"] is not None:
            lista_produse = lista_produse.filter(id_produs=date["id_produs"])
        if date["pret_min"] is not None:
            lista_produse = lista_produse.filter(pret__gte=date["pret_min"])
        if date["pret_max"] is not None:
            lista_produse = lista_produse.filter(pret__lte=date["pret_max"])
        if date["stoc"] is not None:
            lista_produse = lista_produse.filter(stoc=date["stoc"])
        # filtre vectori
        if date["marimi_disponibile"] is not None:
            lista_produse = lista_produse.filter(
                marimi_disponibile__contains=[date["marimi_disponibile"]]
            )
        if date["taguri"]:
            lista_produse = lista_produse.filter(
                taguri__contains=[date["taguri"]]
            )
        # filtre optiuni
        if date["tip_inchidere"]:
            lista_produse = lista_produse.filter(
                tip_inchidere=date["tip_inchidere"]
            )
        if date["impermeabil"] == "da":
            lista_produse = lista_produse.filter(impermeabil=True)
        elif date["impermeabil"] == "nu":
            lista_produse = lista_produse.filter(impermeabil=False)
        # filtru imagine
        if date["imagine"] == "da":
            lista_produse = lista_produse.exclude(
                Q(imagine="") | Q(imagine__isnull=True)
            )
        elif date["imagine"] == "nu":
            lista_produse = lista_produse.filter(
                Q(imagine="") | Q(imagine__isnull=True)
            )
        # filtre date
        if date["data_lansare"]:
            lista_produse = lista_produse.filter(
                data_lansare=date["data_lansare"]
            )
        if date["data_adaugare"]:
            lista_produse = lista_produse.filter(
                data_adaugare__gte=date["data_adaugare"]
            )
        # filtre chei externe
        if date["categorie"]:
            lista_produse = lista_produse.filter(categorie=date["categorie"])
        if date["brand"]:
            lista_produse = lista_produse.filter(brand=date["brand"])
        if date["colectie"]:
            lista_produse = lista_produse.filter(colectie=date["colectie"])
        # filtru materiale
        if date["materiale"]:
            lista_produse = lista_produse.filter(materiale=date["materiale"])

        # # LABORATORUL 5 - TASK 2, CERINTA 7: numar produse pagina
        # produse_pe_pagina = int(
        #     date["produse_pe_pagina"] or settings.PROD_PER_PAG
        # )

        # LABORATORUL 11 - TASK 1, CERINTA 3: memorare paginare
        if date["produse_pe_pagina"]:
            numar_produse = int(date["produse_pe_pagina"])

            if numar_produse != produse_pe_pagina:
                produse_pe_pagina = numar_produse
                cache.set(cheie_paginare, produse_pe_pagina, timeout=None)

        # LABORATORUL 5 - TASK 2, CERINTA 8: numar coloane
        nr_coloane = int(date["nr_coloane"] or "3")
        # LABORATORUL 5 - TASK 2, CERINTA 7: avertisment repaginare
        paginare_anterioara = request.GET.get("produse_pe_pagina_anterioare")
        if paginare_anterioara and paginare_anterioara != str(produse_pe_pagina):
            messages.warning(
                request,
                "In urma repaginarii, este posibil sa fi sarit peste unele produse sau sa vedeti din nou produse deja vizualizate."
            )

    # # LABORATORUL 4 - TASK QUERYSETS, CERINTA 4: Filtrarea produselor dupa tagul activ
    # tag = request.GET.get("tag")
    # if tag:
    #     lista_produse = lista_produse.filter(taguri__contains=[tag])

    # LABORATORUL 4 - TASK QUERYSETS, CERINTA 5: Filtrarea produselor dupa toate tagurile active
    taguri_active = request.GET.getlist("tag")
    if taguri_active:
        lista_produse = lista_produse.filter(taguri__contains=taguri_active)

    # # Sortarea produselor
    # if coloana is not None:
    #     if sort == "a":
    #         lista_produse = lista_produse.order_by(coloana)
    #     elif sort == "d":
    #         lista_produse = lista_produse.order_by("-" + coloana)

    # # LABORATORUL 4 - TASK QUERYSETS, CERINTA 6: Asigurarea unei ordini stabile pentru paginare
    # if coloana is not None and sort is not None:
    #     if sort == "a":
    #         lista_produse = lista_produse.order_by(coloana, "id_produs")
    #     elif sort == "d":
    #         lista_produse = lista_produse.order_by("-" + coloana, "id_produs")
    # else:
    #     lista_produse = lista_produse.order_by("id_produs")

    # LABORATORUL 4 - TASK QUERYSETS, CERINTA 6: Asigurarea unei ordini stabile pentru paginare
    if coloana is not None and sort is not None:
        if sort == "a":
            lista_produse = lista_produse.order_by(coloana, "id_produs")
        elif sort == "d":
            lista_produse = lista_produse.order_by("-" + coloana, "id_produs")
        # LABORATOR 5 - TASK 1 - confirmare sortare
        messages.success(request, f"Sortarea produselor dupa {coloana} a fost aplicata.")
    else:
        lista_produse = lista_produse.order_by("id_produs")


    # LABORATORUL 10 - TASK 1, CERINTA 3: indisponibile la final
    lista_produse = list(lista_produse.exclude(stoc=0)) + list(lista_produse.filter(stoc=0))

    # LABORATORUL 4 - TASK QUERYSETS, CERINTA 6: Preluarea numarului paginii
    nr_pagina = request.GET.get("pagina", 1)

    # # Paginarea produselor filtrate si sortate
    # paginator = Paginator(lista_produse, settings.PROD_PER_PAG)
    # LABORATORUL 5 - TASK 2, CERINTA 7: paginare configurabila
    paginator = Paginator(lista_produse, produse_pe_pagina)

    # LABORATOR 5 - TASK 1 - numar pagini generate
    messages.debug(request, f"Numar total de pagini: {paginator.num_pages}")
    # LABORATOR 5 - TASK 1 - lipsa produse
    if paginator.count == 0:
        messages.info(request, "Nu exista produse care corespund criteriilor selectate.")

    # # Numere invalide
    # try:
    #     pagina = paginator.page(nr_pagina)
    # except PageNotAnInteger:
    #     pagina = paginator.page(1)
    # except EmptyPage:
    #     pagina = paginator.page(1)

    # Numere invalide
    try:
        pagina = paginator.page(nr_pagina)
    except PageNotAnInteger:
        # LABORATOR 5 - TASK 1 - numar pagina invalid
        messages.warning(request, "Numarul paginii trebuie sa fie intreg. Se afiseaza prima pagina.")
        pagina = paginator.page(1)
    except EmptyPage:
        # LABORATOR 5 - TASK 1 - pagina inexistenta
        messages.warning(request, "Pagina solicitata nu exista. Se afiseaza prima pagina.")
        pagina = paginator.page(1)

    # return render(request, "website_magazin/produse.html", {
    #     "produse": lista_produse,
    #     # LABORATORUL 4 - TASK QUERYSETS, CERINTA 4: Transmiterea pragului pentru stoc limitat
    #     "STOC_MIN": settings.STOC_MIN,
    #     # LABORATORUL 4 - TASK QUERYSETS, CERINTA 5: Transmiterea tagurilor active si pastrarea param
    #     "taguri_active": taguri_active,
    #     "sort": sort,
    #     "coloana": coloana
    # })

    # LABORATORUL 5 - TASK 2, CERINTA 3: pastrare parametri paginare
    parametri_paginare = date_formular.copy()
    parametri_paginare.pop("pagina", None)
    parametri_paginare.pop("produse_pe_pagina_anterioare", None)
    # pastrare filtre taguri
    parametri_fara_tag = parametri_paginare.copy()
    parametri_fara_tag.pop("tag", None)

    return render(request, "website_magazin/produse.html", {
    # LABORATORUL 4 - TASK QUERYSETS, CERINTA 6: Transmiterea produselor din pagina curenta
    "produse": pagina.object_list,
    # LABORATORUL 4 - TASK QUERYSETS, CERINTA 4: Transmiterea pragului pentru stoc limitat
    "STOC_MIN": settings.STOC_MIN,
    # LABORATORUL 4 - TASK QUERYSETS, CERINTA 5: Transmiterea tagurilor active si pastrarea param
    "taguri_active": taguri_active,
    "sort": sort,
    "coloana": coloana,
    # LABORATORUL 4 - TASK QUERYSETS, CERINTA 6: Transmiterea obiectului Page
    "pagina": pagina,
    # LABORATORUL 4 - TASK QUERYSETS, CERINTA 7: Transmiterea categoriei catre template
    "categorie": categorie,
    # LABORATORUL 5 - TASK 2, CERINTA 1: transmitere formular
    "formular": formular,
    # LABORATORUL 5 - TASK 2, CERINTA 7: transmitere paginare
    "produse_pe_pagina": produse_pe_pagina,
    # LABORATORUL 5 - TASK 2, CERINTA 8: transmitere coloane
    "nr_coloane": nr_coloane,
    # LABORATORUL 5 - TASK 2, CERINTA 3: transmitere parametri paginare
    "parametri_paginare": parametri_paginare.urlencode(),
    # transmitere filtre taguri
    "parametri_fara_tag": parametri_fara_tag.urlencode(),
    "lista_parametri_fara_tag": parametri_fara_tag.lists()
    })

# LABORATORUL 4 - TASK QUERYSETS, CERINTA 2: Afisarea produsului individual
def detalii_produs(request, id_produs):
    # url = request.build_absolute_uri()
    # ip_client = request.ip_client
    # parametri = request.GET.dict()

    # LABORATORUL 9 - TASK 4 - salvare accesare persistenta
    # LABORATORUL 11 - TASK 3: asociere accesare
    # accesare = request.accesare = Accesare.objects.create(
    #     url=url,
    #     ip_client=ip_client,
    #     parametri=parametri
    # )

    # produs = Produs.objects.get(id_produs=id_produs)
    # Produse inexistente
    try:
        produs = Produs.objects.get(id_produs=id_produs)

        # LABORATOR 7 - TASK 4 - DEBUG: incarcare detalii produs
        logger_debug.debug(
            "Afisare detalii produs: id_produs=%s",
            id_produs
        )

    except Produs.DoesNotExist:
        return render(request, "website_magazin/eroare_produs.html", status=404)

    # return render(request, "website_magazin/produs.html", {
    #     "produs": produs

    # LABORATOR 7 - TASK 2 - CERINTA 2: salvare vizualizare produs
    if request.user.is_authenticated:
        Vizualizare.objects.create(
            utilizator=request.user,
            produs=produs
        )

        # LABORATOR 7 - TASK 2 - CERINTA 4: stergere vizualizare veche
        vizualizari = Vizualizare.objects.filter(
            utilizator=request.user
        ).order_by("data_vizualizarii")

        if vizualizari.count() > settings.NUMAR_MAXIM_VIZUALIZARI:
            vizualizari.first().delete()

    # 3 produse din acceasi categorie
    K = 3
    produse_similare = Produs.objects.filter(
        categorie=produs.categorie
    ).exclude(
        id_produs=produs.id_produs
    ).order_by('?')[:K]

    # LABORATORUL 10 - TASK 1, CERINTA 3: ordonare produse similare
    produse_similare = sorted(produse_similare, key=lambda p: p.stoc == 0)

    # Transmitem catre template
    return render(request, "website_magazin/produs.html", {
        "produs": produs,
        "produse_similare": produse_similare,
        # LABORATORUL 4 - TASK QUERYSETS, CERINTA 4: Stoc limitat
        "STOC_MIN": settings.STOC_MIN
    })

# LABORATORUL 5 - TASK 3, CERINTA 1.M: generare cod, ex: KS-583291-C
def genereaza_cod_cerere():
    return f"KS-{random.randint(100000, 999999)}-C"

# LABORATORUL 5 - TASK 3, CERINTA 5.a: creare folder
def creeaza_folder(cale):
    try:
        os.listdir(cale)
    except FileNotFoundError:
        os.mkdir(cale)


# LABORATORUL 5 - TASK 3, CERINTA 5.a: initializare foldere
def initializeaza_foldere_mesaje():
    folder_mesaje = os.path.join(
        os.path.dirname(__file__),
        "Mesaje_nerezolvate"
    )

    creeaza_folder(folder_mesaje)

    for departament in Departament.objects.all():
        folder_departament = os.path.join(
            folder_mesaje,
            departament.nume
        )

        creeaza_folder(folder_departament)

    return folder_mesaje

# LABORATORUL 5 - TASK 3, CERINTA 1: pagina contact
def contact(request):

    # LABORATORUL 1 - CERINTA 4: inregistrare accesare
    # url = request.build_absolute_uri()
    ip_client = request.ip_client
    # parametri = request.GET.dict()

    # LABORATORUL 9 - TASK 4 - salvare accesare persistenta
    # LABORATORUL 11 - TASK 3: asociere accesare
    # accesare = request.accesare = Accesare.objects.create(
    #     url=url,
    #     ip_client=ip_client,
    #     parametri=parametri
    # )

    # LABORATORUL 5 - TASK 3, CERINTA 1: preluare formular
    if request.method == "POST":
        # LABORATORUL 5 - TASK 3, CERINTA 5.c, 5.d: moment primire mesaj
        timestamp = time.time()

        formular = ContactForm(request.POST, request.FILES)
        # LABORATORUL 5 - TASK 3, CERINTA 2: validare formular
        if formular.is_valid():
            # LABORATORUL 5 - TASK 3, CERINTA 4: preprocesare date
            date_mesaj = formular.cleaned_data.copy()

            # LABORATORUL 5 - TASK 3, CERINTA 4.a: preprocesare varsta
            ani, luni = calculeaza_varsta(date_mesaj["data_nasterii"])
            date_mesaj["varsta"] = f"{ani} de ani si {luni} luni"
            del date_mesaj["data_nasterii"]
            # LABORATORUL 5 - TASK 3, CERINTA 4.b: comasare spatii
            mesaj = date_mesaj["mesaj"]
            mesaj = re.sub(r" +", " ", mesaj)
            # LABORATORUL 5 - TASK 3, CERINTA 4.c: majuscule dupa terminatori
            mesaj_modificat = ""
            dupa_terminator = False

            for caracter in mesaj:
                if caracter in ".?!":
                    dupa_terminator = True
                elif dupa_terminator and caracter.isalpha():
                    caracter = caracter.upper()
                    dupa_terminator = False
                elif not caracter.isspace():
                    dupa_terminator = False

                mesaj_modificat += caracter

            mesaj = mesaj_modificat

            # LABORATORUL 5 - TASK 3, CERINTA 4.b: conversie paragrafe HTML
            mesaj_html = ""

            for paragraf in mesaj.splitlines():
                mesaj_html += f"<p>{escape(paragraf)}</p>"

            date_mesaj["mesaj"] = mesaj_html
            # LABORATORUL 5 - TASK 3, CERINTA 4.d: stabilire caracter urgent
            minim_cerut = minim_zile_pentru_tip(date_mesaj["tip_mesaj"])
            date_mesaj["urgent"] = date_mesaj["minim_zile_asteptare"] == minim_cerut

            # LABORATORUL 5 - TASK 3, CERINTA 5.a: initializare foldere
            folder_mesaje = initializeaza_foldere_mesaje()

            # LABORATORUL 5 - TASK 3, CERINTA 5.b: pregatire date JSON
            folder_destinatie = os.path.join(
                folder_mesaje,
                date_mesaj["departament"].nume
            )

            del date_mesaj["confirmare_email"]

            date_mesaj["tip_mesaj"] = date_mesaj["tip_mesaj"].nume
            date_mesaj["departament"] = date_mesaj["departament"].nume

            # LABORATORUL 5 - TASK 3, CERINTA 5.c, 4.d: denumire fisier
            # timestamp = time.time()
            nume_fisier = f"mesaj_{timestamp}"

            if date_mesaj["urgent"]:
                nume_fisier += "_urgent"

            # LABORATORUL 5 - TASK 3, CERINTA 5.b: salvare imagini
            for camp in ["imagine1", "imagine2", "imagine3"]:
                imagine = date_mesaj[camp]

                if imagine:
                    nume_imagine = f"{nume_fisier}_{camp}_{imagine.name}"
                    cale_imagine = os.path.join(folder_destinatie, nume_imagine)

                    with open(cale_imagine, "wb") as f:
                        for fragment in imagine.chunks():
                            f.write(fragment)

                    date_mesaj[camp] = nume_imagine

            # LABORATORUL 5 - TASK 3, CERINTA 5.d: date sosire mesaj
            date_mesaj["ip"] = ip_client
            date_mesaj["data"] = time.strftime("%Y-%m-%d", time.localtime(timestamp))
            date_mesaj["ora"] = time.strftime("%H:%M:%S", time.localtime(timestamp))

            # LABORATORUL 5 - TASK 3, CERINTA 5.b: salvare JSON
            cale_fisier = os.path.join(
                folder_destinatie,
                nume_fisier + ".json"
            )

            with open(cale_fisier, "w", encoding="utf-8") as f:
                json.dump(date_mesaj, f, indent=4)

    else:
        formular = ContactForm(
            initial={"cod_cerere": genereaza_cod_cerere()}
        )

    # LABORATORUL 5 - TASK 3, CERINTA 1.G: preluare tipuri
    tipuri_mesaje = TipMesaj.objects.all()

    # LABORATORUL 5 - TASK 3, CERINTA 1: afisare formular
    return render(request, "website_magazin/contact.html", {
        "formular": formular,
        "tipuri_mesaje": tipuri_mesaje
    })

# # LABORATOR 7 - TASK 2 - CERINTA 7: afisare formular promotii
# def promotii(request):

#     formular = PromotieForm()

#     return render(request, "website_magazin/promotii.html", {
#         "formular": formular
#     })



# LABORATOR 7 - TASK 2 - CERINTELE 8, 9: procesare promotii
def promotii(request):

    if request.method == "POST":
        formular = PromotieForm(request.POST)

        if formular.is_valid():

            # LABORATOR 7 - TASK 2 - CERINTA 8: salvare promotie
            promotie = Promotie.objects.create(
                nume=formular.cleaned_data["nume"],
                data_expirare=timezone.now() + timedelta(
                    days=formular.cleaned_data["timp_promotie"]
                ),
                subiect=formular.cleaned_data["subiect"],
                mesaj=formular.cleaned_data["mesaj"]
            )

            categorii = formular.cleaned_data["categorii"]
            promotie.categorii.set(categorii)

            # LABORATOR 7 - TASK 2 - CERINTA 8: prag vizualizari
            K = 2

            # LABORATOR 7 - TASK 2 - CERINTA 8: grupare utilizatori
            utilizatori_pe_categorie = {}

            for categorie in categorii:
                utilizatori_eligibili = []

                for utilizator in Utilizator.objects.all():
                    numar_vizualizari = Vizualizare.objects.filter(
                        utilizator=utilizator,
                        produs__categorie=categorie
                    ).count()

                    if numar_vizualizari >= K:
                        utilizatori_eligibili.append(utilizator)

                utilizatori_pe_categorie[categorie.nume] = utilizatori_eligibili

            # LABORATOR 7 - TASK 2 - CERINTA 9: alegere sabloane
            sabloane = {
                "Fitness": "website_magazin/promotie_fitness.txt",
                "Outdoor": "website_magazin/promotie_outdoor.txt"
            }


            # LABORATOR 7 - TASK 2 - CERINTA 9: pregatire emailuri
            lista_emailuri = []

            for categorie in categorii:

                destinatari = [
                    utilizator.email
                    for utilizator in utilizatori_pe_categorie[categorie.nume]
                    if utilizator.email
                ]

                if destinatari:
                    context = {
                        "subiect": promotie.subiect,
                        "mesaj": promotie.mesaj,
                        "nume_promotie": promotie.nume,
                        "data_expirare": promotie.data_expirare.strftime("%d.%m.%Y")
                    }

                    mesaj_email = render_to_string(
                        sabloane[categorie.nume],
                        context
                    )

                    lista_emailuri.append((
                        promotie.subiect,
                        mesaj_email,
                        settings.DEFAULT_FROM_EMAIL,
                        destinatari
                    ))

            # LABORATOR 7 - TASK 2 - CERINTA 9: trimitere emailuri
            send_mass_mail(lista_emailuri)

            return redirect("promotii")

    else:
        formular = PromotieForm()

    return render(request, "website_magazin/promotii.html", {
        "formular": formular
    })



# LABORATORUL 5 - TASK 3, CERINTA 5.e: afisare mesaje
def mesaje(request):
    # url = request.build_absolute_uri()
    # ip_client = request.ip_client
    # parametri = request.GET.dict()

    # LABORATORUL 9 - TASK 4 - salvare accesare persistenta
    # LABORATORUL 11 - TASK 3: asociere accesare
    # accesare = request.accesare = Accesare.objects.create(
    #     url=url,
    #     ip_client=ip_client,
    #     parametri=parametri
    # )

    departament = request.GET.get("departament")
    data = request.GET.get("data")

    lista_mesaje = []

    # verificare departament
    if departament and data and Departament.objects.filter(nume=departament).exists():

        # LABORATORUL 5 - TASK 3, CERINTA 5.a: initializare foldere
        folder_mesaje = initializeaza_foldere_mesaje()
        folder_departament = os.path.join(folder_mesaje, departament)

        # LABORATORUL 5 - TASK 3, CERINTA 5.e: citire fisiere
        for nume_fisier in os.listdir(folder_departament):
            if nume_fisier.endswith(".json"):
                cale_fisier = os.path.join(
                    folder_departament,
                    nume_fisier
                )

                with open(cale_fisier, "r", encoding="utf-8") as f:
                    date_mesaj = json.load(f)

                # LABORATORUL 5 - TASK 3, CERINTA 5.e: filtrare data
                data_mesaj = date_mesaj.get("data", "")

                if data_mesaj == data or data_mesaj.startswith(data + "-"):
                    lista_mesaje.append(date_mesaj)

    # LABORATORUL 5 - TASK 3, CERINTA 5.e: randare template
    return render(request, "website_magazin/mesaje.html", {
        "lista_mesaje": lista_mesaje,
        "departament": departament,
        "data": data
    })

# LABORATORUL 5 - TASK 4, CERINTA 1: pagina adaugare produs
def adaugare_produs(request):

    # LABORATORUL 8, TASK 2, CERINTA 3 - verificare permisiune
    if not request.user.has_perm("website_magazin.add_produs"):

        # LABORATORUL 8, TASK 2, CERINTA 3 - contorizare sesiune
        numar_403 = request.session.get("numar_403", 0) + 1
        request.session["numar_403"] = numar_403

        return HttpResponseForbidden(
            render(
                request,
                "website_magazin/403.html",
                {
                    "titlu": "Eroare adaugare produse",
                    "mesaj_personalizat": "Nu ai voie sa adaugi incaltaminte.",
                    "numar_403": numar_403,
                    "N_MAX_403": settings.N_MAX_403,
                }
            )
        )

    # LABORATORUL 1 - CERINTA 4: inregistrare accesare
    # url = request.build_absolute_uri()
    # ip_client = request.ip_client
    # parametri = request.GET.dict()

    # LABORATORUL 9 - TASK 4 - salvare accesare persistenta
    # LABORATORUL 11 - TASK 3: asociere accesare
    # accesare = request.accesare = Accesare.objects.create(
    #     url=url,
    #     ip_client=ip_client,
    #     parametri=parametri
    # )

    # LABORATORUL 5 - TASK 4, CERINTA 1: preluare formular
    if request.method == "POST":
        formular = AdaugareProdusForm(request.POST)

        if formular.is_valid():

            # LABORATORUL 5 - TASK 4, CERINTA 10: salvare initiala
            produs = formular.save(commit=False)

            # LABORATORUL 5 - TASK 4, CERINTA 3: calcul pret
            pret_achizitie = formular.cleaned_data["pret_achizitie"]
            adaos_comercial = formular.cleaned_data["adaos_comercial"]

            produs.pret = pret_achizitie + adaos_comercial

            # LABORATORUL 5 - TASK 4, CERINTA 10: salvare finala
            # produs.save()

            # LABORATOR 7 - TASK 3 - CERINTA 3: tratare exceptii
            try:
                # raise Exception("Eroare de test pentru notificarea administratorilor") - pt test
                produs.save()

            except Exception as eroare:

                # LABORATOR 7 - TASK 4 - ERROR: salvare produs
                logger_error.error(
                    "Eroare la salvarea produsului: %s",
                    eroare
                )

                subiect = "Eroare la adaugarea unui produs - KomfortSchuhe"

                mesaj = (
                    "A aparut o eroare la salvarea unui produs in baza de date.\n"
                    f"Tip eroare: {type(eroare).__name__}\n"
                    f"Detalii: {eroare}"
                )

                html = f"""
                <html>
                <body>
                    <h1 style="color: red;">{escape(subiect)}</h1>

                    <p>A aparut o eroare la salvarea unui produs.</p>

                    <div style="background-color: red; color: white; padding: 10px;">
                        {escape(type(eroare).__name__)}: {escape(str(eroare))}
                    </div>
                </body>
                </html>
                """

                mail_admins(
                    subject=subiect,
                    message=mesaj,
                    html_message=html
                )

                messages.error(
                    request,
                    "Produsul nu a putut fi salvat din cauza unei erori tehnice. Administratorii au fost notificati."
                )

                return render(request, "website_magazin/adaugare_produs.html", {
                    "formular": formular
                })

            return redirect("adaugare_produs")

    else:
        formular = AdaugareProdusForm()

    return render(request, "website_magazin/adaugare_produs.html", {
        "formular": formular
    })


# LABORATORUL 7 - TASK 1 - CERINTELE 3, 4: trimitere email confirmare
def trimite_email_confirmare(request, utilizator):

    # LABORATORUL 7 - TASK 1 - CERINTA 3: generare link
    link_confirmare = request.build_absolute_uri(
        reverse("confirma_mail", kwargs={"cod": utilizator.cod})
    )

    context = {
        "nume": utilizator.last_name,
        "prenume": utilizator.first_name,
        "username": utilizator.username,
        "link_confirmare": link_confirmare
    }

    continut_html = render_to_string(
        "website_magazin/email_confirmare.html",
        context
    )

    email = EmailMultiAlternatives(
        subject="Confirma adresa de email - KomfortSchuhe",
        body=f"Buna ziua, {utilizator.first_name}! Acceseaza linkul pentru confirmarea adresei de email: {link_confirmare}",
        from_email=settings.DEFAULT_FROM_EMAIL,
        to=[utilizator.email]
    )

    email.attach_alternative(continut_html, "text/html")

    # LABORATORUL 7 - TASK 1 - CERINTA 4: atasare logo
    with open(settings.BASE_DIR / "website_magazin" / "static" / "website_magazin" / "imagini" / "logo.jpg", "rb") as fisier:
        logo = MIMEImage(fisier.read())

    logo.add_header("Content-ID", "<logo_site>")
    logo.add_header("Content-Disposition", "inline", filename="logo.jpg")

    email.attach(logo)
    # email.send()
    try:
        email.send()

    except Exception as eroare:

        # LABORATOR 7 - TASK 4 - ERROR: trimitere email
        logger_error.error(
            "Eroare la trimiterea emailului de confirmare pentru utilizatorul %s: %s",
            utilizator.username,
            eroare
        )

        raise




# LABORATORUL 6 - TASK 2 - CERINTA 3: view inregistrare utilizator
def inregistrare(request):

    if request.method == "POST":
        formular = InregistrareForm(request.POST)

        # LABORATOR 7 - TASK 3 - CERINTA 2: blocare username admin
        username_incercat = request.POST.get("username", "").strip()

        if username_incercat.casefold() == "admin":
            email_incercare = request.POST.get("email", "").strip()

            # LABORATOR 7 - TASK 4 - CRITICAL: username rezervat
            logger_critical.critical(
                "Incercare de inregistrare cu username-ul rezervat admin. Email: %s",
                email_incercare
            )

            # Notificare administratori
            subiect = "Cineva incearca sa ne preia site-ul"

            mesaj = (
            "A fost detectata o incercare de inregistrare "
            "cu username-ul rezervat 'admin'.\n"
            f"Adresa de e-mail folosita: {email_incercare}"
            )

            html = f"""
            <html>
            <body>
                <h1 style="color: red;">{escape(subiect)}</h1>
                <p>
                    A fost detectata o incercare de inregistrare
                    cu username-ul rezervat 'admin'.
                </p>

            <p>Adresa de e-mail folosita: {escape(email_incercare)}</p>
            </body>
            </html>
            """

            mail_admins(
                subject=subiect,
                message=mesaj,
                html_message=html
            )

            # Afisare eroare in formular
            formular.add_error(
                "username",
                "Nu poti folosi username-ul 'admin'."
            )

        if formular.is_valid():

            # LABORATOR 7 - TASK 1 - CERINTA 2 - generare cod
            caractere = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
            formular.instance.cod = "".join(
                random.choice(caractere) for i in range(16)
            )

            # LABORATOR 7 - TASK 1 - CERINTA 10 - salvare data generare
            formular.instance.cod_generat_la = timezone.now()

            utilizator = formular.save()

            # LABORATOR 7 - TASK 4 - INFO: inregistrare utilizator
            logger_info.info(
                "Utilizator inregistrat: %s",
                utilizator.username
            )

            # LABORATOR 7 - TASK 1 - CERINTELE 3, 4 - trimitere email
            trimite_email_confirmare(request, utilizator)

            return redirect("autentificare")

    else:
        formular = InregistrareForm()

    return render(request, "website_magazin/inregistrare.html", {
        "formular": formular
    })


# # LABORATORUL 6 - TASK 2, CERINTA 4: view autentificare
# def autentificare(request):

#     if request.method == "POST":
#         formular = AutentificareForm(request, data=request.POST)

#         if formular.is_valid():
#             utilizator = formular.get_user()
#             # LABORATOR 7 - TASK 1 - CERINTA 8, 9 - verificare email
#             if not utilizator.email_confirmat:
#                 messages.error(
#                     request,
#                     "Trebuie sa confirmi adresa de email inainte de autentificare."
#                 )
#                 return render(request, "website_magazin/autentificare.html", {
#                     "formular": formular,
#                     "poate_retrimite_email": True,
#                     "username_neconfirmat": utilizator.username
#                 })

#             login(request, utilizator)

#             # LABORATORUL 6 - TASK 2, CERINTA 4: durata sesiune
#             if formular.cleaned_data["ramane_logat"]:
#                 request.session.set_expiry(86400)
#             else:
#                 request.session.set_expiry(0)

#             return redirect("profil")

#     else:
#         formular = AutentificareForm(request)

#     return render(request, "website_magazin/autentificare.html", {
#         "formular": formular
#     })

# LABORATOR 7 - TASK 3 - CERINTELE 1.1-1.10: securizare autentificare
def autentificare(request):

    if request.method == "POST":

        username = request.POST.get("username", "").strip()

        if username:
            # LABORATOR 7 - TASK 3 - CERINTA 1.10: stergere incercari vechi
            IncercareAutentificare.objects.filter(
                username=username,
                data__lte=timezone.now() - timedelta(
                    minutes=settings.LOGIN_MIN
                )
            ).delete()

            # LABORATOR 7 - TASK 3 - CERINTA 1.4: verificare blocare
            utilizator_blocat = Utilizator.objects.filter(
                username=username
            ).first()

            if utilizator_blocat and utilizator_blocat.blocat_pana_la:

                if utilizator_blocat.blocat_pana_la > timezone.now():

                    # LABORATOR 7 - TASK 4 - WARNING: acces cont blocat
                    logger_warning.warning(
                        "Incercare de autentificare pentru cont blocat: username=%s, IP=%s",
                        username,
                        request.ip_client
                    )

                    formular = AutentificareForm(request, data=request.POST)

                    return render(request, "website_magazin/autentificare.html", {
                        "formular": formular,
                        "cont_blocat": True,
                        "blocat_pana_la": utilizator_blocat.blocat_pana_la,
                        "username_blocat": username
                    })

                else:
                    # LABORATOR 7 - TASK 3 - CERINTA 1.4: deblocare automata
                    utilizator_blocat.blocat_pana_la = None
                    utilizator_blocat.cod_deblocare = None

                    utilizator_blocat.save(update_fields=[
                        "blocat_pana_la",
                        "cod_deblocare"
                    ])

        formular = AutentificareForm(request, data=request.POST)

        if formular.is_valid():


            utilizator = formular.get_user()

            # LABORATORUL 8, TASK 4 - verificare cont blocat de moderator
            if utilizator.blocat:

                logger_warning.warning(
                    "Incercare de autentificare pentru cont blocat de moderator: username=%s, IP=%s",
                    utilizator.username,
                    request.ip_client
                )

                return render(request, "website_magazin/autentificare.html", {
                    "formular": formular,
                    "cont_blocat_moderator": True,
                    "username_blocat": utilizator.username
                })

            # LABORATOR 7 - TASK 1 - CERINTA 8, 9: verificare email
            if not utilizator.email_confirmat:
                messages.error(
                    request,
                    "Trebuie sa confirmi adresa de email inainte de autentificare."
                )
                return render(request, "website_magazin/autentificare.html", {
                    "formular": formular,
                    "poate_retrimite_email": True,
                    "username_neconfirmat": utilizator.username
                })


            # LABORATOR 7 - TASK 3 - CERINTA 1.9: resetare incercari
            IncercareAutentificare.objects.filter(
                username=utilizator.username
            ).delete()

            login(request, utilizator)

            # LABORATOR 7 - TASK 4 - INFO: autentificare reusita
            logger_info.info(
                "Autentificare reusita: %s",
                utilizator.username
            )

            # LABORATORUL 6 - TASK 2 - CERINTA 4: durata sesiune
            if formular.cleaned_data["ramane_logat"]:
                request.session.set_expiry(86400)
            else:
                request.session.set_expiry(0)

            return redirect("profil")

        else:

            if username:

                # LABORATOR 7 - TASK 4 - WARNING: autentificare esuata
                logger_warning.warning(
                    "Autentificare esuata pentru username: %s, IP: %s",
                    username,
                    request.ip_client
                )

                # LABORATOR 7 - TASK 3 - CERINTA 1.3: salvare incercare
                IncercareAutentificare.objects.create(
                    username=username,
                    ip=request.ip_client
                )

                numar_incercari = IncercareAutentificare.objects.filter(
                    username=username
                ).count()

                # LABORATOR 7 - TASK 3 - CERINTA 1.4: suspendare cont
                if numar_incercari > settings.LOGIN_K2 and utilizator_blocat:

                    utilizator_blocat.blocat_pana_la = timezone.now() + timedelta(
                        minutes=settings.LOGIN_T
                    )

                    utilizator_blocat.save(update_fields=[
                        "blocat_pana_la"
                    ])

                    # LABORATOR 7 - TASK 4 - CRITICAL: suspendare cont
                    logger_critical.critical(
                        "Contul %s a fost suspendat dupa %s incercari esuate. IP: %s",
                        username,
                        numar_incercari,
                        request.ip_client
                    )

                    return render(request, "website_magazin/autentificare.html", {
                        "formular": formular,
                        "cont_blocat": True,
                        "blocat_pana_la": utilizator_blocat.blocat_pana_la,
                        "username_blocat": username
                    })


                # LABORATOR 7 - TASK 3 - CERINTA 1.1: notificare administratori
                if numar_incercari == settings.LOGIN_K1:

                    subiect = "Logari suspecte"
                    ip = request.ip_client

                    mesaj_admin = (
                        f"Au fost detectate {numar_incercari} incercari esuate de autentificare.\n"
                        f"Username: {username}\n"
                        f"IP: {ip}"
                    )

                    html_admin = f"""
                    <html>
                    <body>
                        <h1 style="color: red;">{escape(subiect)}</h1>
                        <p>Au fost detectate {numar_incercari} incercari esuate de autentificare.</p>
                        <p>Username: {escape(username)}</p>
                        <p>IP: {escape(ip)}</p>
                    </body>
                    </html>
                    """

                    mail_admins(
                        subject=subiect,
                        message=mesaj_admin,
                        html_message=html_admin
                    )

                    # LABORATOR 7 - TASK 3 - CERINTA 1.2: notificare utilizator
                    utilizator = Utilizator.objects.filter(
                        username=username
                    ).first()

                    if utilizator and utilizator.email:

                        subiect_user = "Atentionare de securitate"

                        mesaj_user = (
                            f"Buna, {utilizator.username}!\n\n"
                            "Au fost detectate mai multe incercari esuate de autentificare "
                            "pentru contul tau.\n"
                            "Iti recomandam sa iti schimbi parola."
                        )

                        html_user = f"""
                        <html>
                        <body>
                            <h1 style="color: red;">{escape(subiect_user)}</h1>
                            <p>Au fost detectate mai multe incercari esuate de autentificare pentru contul tau.</p>
                            <p>Iti recomandam sa iti schimbi parola.</p>
                        </body>
                        </html>
                        """

                        email = EmailMultiAlternatives(
                            subject=subiect_user,
                            body=mesaj_user,
                            from_email=settings.DEFAULT_FROM_EMAIL,
                            to=[utilizator.email]
                        )

                        email.attach_alternative(html_user, "text/html")
                        email.send()

    else:
        formular = AutentificareForm(request)

    return render(request, "website_magazin/autentificare.html", {
        "formular": formular
    })


# LABORATOR 7 - TASK 3 - CERINTA 1.5: solicitare deblocare
def solicita_deblocare(request):

    if request.method == "POST":

        username = request.POST.get("username", "").strip()
        utilizator = Utilizator.objects.filter(username=username).first()

        if utilizator and utilizator.blocat_pana_la and utilizator.blocat_pana_la > timezone.now():

            if utilizator.email:

                caractere = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
                utilizator.cod_deblocare = "".join(
                    random.choice(caractere) for i in range(32)
                )

                utilizator.save(update_fields=["cod_deblocare"])

                link_deblocare = request.build_absolute_uri(
                    reverse("deblocheaza_cont", kwargs={
                        "cod": utilizator.cod_deblocare
                    })
                )

                data_deblocare = timezone.localtime(
                    utilizator.blocat_pana_la
                ).strftime("%d.%m.%Y, %H:%M")

                subiect = "Deblocare cont - KomfortSchuhe"

                mesaj = (
                    f"Buna, {utilizator.username}!\n\n"
                    "Pentru a debloca contul, acceseaza linkul de mai jos:\n"
                    f"{link_deblocare}\n\n"
                    f"Linkul poate fi folosit o singura data si expira la {data_deblocare}."
                )

                html = f"""
                <html>
                <body>
                    <h1 style="color: red;">{escape(subiect)}</h1>
                    <p>Buna, {escape(utilizator.username)}!</p>
                    <p>Pentru a debloca contul, acceseaza linkul de mai jos:</p>
                    <p><a href="{escape(link_deblocare)}">cere deblocare</a></p>
                    <p>Linkul poate fi folosit o singura data si expira la {data_deblocare}.</p>
                </body>
                </html>
                """

                email = EmailMultiAlternatives(
                    subject=subiect,
                    body=mesaj,
                    from_email=settings.DEFAULT_FROM_EMAIL,
                    to=[utilizator.email]
                )

                email.attach_alternative(html, "text/html")
                email.send()

                messages.success(
                    request,
                    "Am trimis un email cu linkul de deblocare."
                )

            else:
                messages.error(
                    request,
                    "Contul nu are o adresa de email asociata."
                )

        else:
            messages.error(
                request,
                "Contul nu mai este blocat sau solicitarea nu este valida."
            )

    return redirect("autentificare")


# LABORATOR 7 - TASK 3 - CERINTA 1.7: confirmare deblocare
def deblocheaza_cont(request, cod):

    utilizator = Utilizator.objects.filter(
        cod_deblocare=cod
    ).first()

    if utilizator and utilizator.blocat_pana_la and utilizator.blocat_pana_la > timezone.now():

        utilizator.blocat_pana_la = None
        utilizator.cod_deblocare = None

        utilizator.save(update_fields=[
            "blocat_pana_la",
            "cod_deblocare"
        ])

        # LABORATOR 7 - TASK 3 - CERINTA 1.4: resetare incercari
        IncercareAutentificare.objects.filter(
            username=utilizator.username
        ).delete()

        messages.success(
            request,
            "Contul tau a fost deblocat cu succes."
        )

    else:
        messages.error(
            request,
            "Linkul de deblocare nu mai este valid sau a expirat."
        )

    return redirect("autentificare")


# # LABORATORUL 6 - TASK 2, CERINTA 4: view deconectare
# def deconectare(request):
#     logout(request)
#     return redirect("index")

# LABORATORUL 6 - TASK 2, CERINTA 4: view deconectare
def deconectare(request):

    if request.user.is_authenticated:

        content_type = ContentType.objects.get_for_model(Utilizator)

        permisiune = Permission.objects.filter(
            codename="vizualizeaza_oferta",
            content_type=content_type
        ).first()

        if permisiune:
            # LABORATORUL 8, TASK 3, CERINTA 4 - eliminare permisiune
            request.user.user_permissions.remove(permisiune)

    logout(request)
    return redirect("index")

# LABORATORUL 6 - TASK 2, CERINTA 5: view profil
def profil(request):

    if not request.user.is_authenticated:
        return redirect("autentificare")

    #  utilizator = request.user

    # LABORATORUL 12 - ASPECT: afisare notificari
    if messages.get_messages(request):
        return profil_cache(request)

    # LABORATORUL 11 - TASK 1, CERINTA 2: versiune profil
    versiune = cache.get_or_set(
        f"versiune_profil_{request.user.pk}",
        time.time_ns,
        timeout=None
    )

    # # LABORATORUL 11 - TASK 1, CERINTA 2: memorare profil
    # return cache_page(
    #     60 * 60 * 24 * 5,
    #     key_prefix=f"profil_{request.user.pk}_{versiune}"
    # )(profil_cache)(request)

    # LABORATORUL 11 - TASK 4: disponibilitate clienti
    ora_inchidere = program_clienti(request)["ora_inchidere"]

    # LABORATORUL 11 - TASK 1, CERINTA 2: memorare profil
    return cache_page(
        60 * 60 * 24 * 5,
        key_prefix=f"profil_{request.user.pk}_{versiune}_{ora_inchidere}"
    )(profil_cache)(request)


# LABORATORUL 11 - TASK 1, CERINTA 2: diferentiere utilizatori
@vary_on_cookie
def profil_cache(request):

    utilizator = request.user

    # LABORATORUL 6 - TASK 2, CERINTA 5: date utilizator
    request.session["date_utilizator"] = {
        "username": utilizator.username,
        "nume": utilizator.last_name,
        "prenume": utilizator.first_name,
        "email": utilizator.email,
        "tara": utilizator.tara,
        "judet": utilizator.judet,
        "localitate": utilizator.localitate
    }

    # LABORATORUL 6 - TASK 2, CERINTA 5: date profil
    try:
        profil_utilizator = utilizator.profil

        request.session["date_profil"] = {
            "telefon": profil_utilizator.telefon,
            "strada": profil_utilizator.strada
        }

    except Profil.DoesNotExist:
        request.session["date_profil"] = None

    return render(request, "website_magazin/profil.html", {
        "date_utilizator": request.session["date_utilizator"],
        "date_profil": request.session["date_profil"]
    })

# LABORATORUL 8, TASK 3, CERINTA 3 - acordare permisiune
def accesare_oferta(request):

    if request.user.is_authenticated:

        content_type = ContentType.objects.get_for_model(Utilizator)

        permisiune, _ = Permission.objects.get_or_create(
            codename="vizualizeaza_oferta",
            content_type=content_type,
            defaults={
                "name": "Poate vizualiza oferta"
            }
        )

        request.user.user_permissions.add(permisiune)

        return redirect("oferta")

    return redirect("autentificare")

# LABORATORUL 8, TASK 3, CERINTA 5 - verificare permisiune oferta
def oferta(request):

    if not request.user.has_perm("website_magazin.vizualizeaza_oferta"):

        numar_403 = request.session.get("numar_403", 0) + 1
        request.session["numar_403"] = numar_403

        return HttpResponseForbidden(
            render(
                request,
                "website_magazin/403.html",
                {
                    "titlu": "Eroare afisare oferta",
                    "mesaj_personalizat": "Nu ai voie sa vizualizezi oferta",
                    "numar_403": numar_403,
                    "N_MAX_403": settings.N_MAX_403,
                }
            )
        )

    return render(request, "website_magazin/oferta.html")

# LABORATORUL 6 - TASK 2, CERINTA 5: view schimbare parola
def schimba_parola(request):

    if not request.user.is_authenticated:
        return redirect("autentificare")

    if request.method == "POST":
        formular = PasswordChangeForm(
            user=request.user,
            data=request.POST
        )

        if formular.is_valid():
            formular.save()
            update_session_auth_hash(request, request.user)
            return redirect("profil")

    else:
        formular = PasswordChangeForm(user=request.user)

    return render(request, "website_magazin/schimba_parola.html", {
        "formular": formular
    })

# LABORATORUL 6 - TASK 2, CERINTA 5: view modificare date
def modificare_date(request):

    if not request.user.is_authenticated:
        return redirect("autentificare")

    if request.method == "POST":
        formular = ModificareDateForm(
            request.POST,
            instance=request.user
        )

        # LABORATORUL 9 - TASK 5, CERINTA 4 - verificare modificari
        if not formular.has_changed():
            messages.info(request, "Nu ati modificat nicio informatie.")
            return redirect("modificare_date")

        if formular.is_valid():
            formular.save()

            # LABORATORUL 11 - TASK 1, CERINTA 2: invalidare profil
            cache.delete(f"versiune_profil_{request.user.pk}")

            return redirect("profil")

    else:
        formular = ModificareDateForm(instance=request.user)

    # LABORATORUL 9 - TASK 5, CERINTA 5 - campuri optionale lipsa
    campuri_optionale = {
        "first_name": "Prenume",
        "last_name": "Nume",
        "telefon": "Telefon",
        "strada": "Strada"
    }

    campuri_lipsa = [
        eticheta
        for nume, eticheta in campuri_optionale.items()
        if not formular[nume].initial
    ]

    # LABORATORUL 9 - TASK 5, CERINTA 6 - mesaj lista campuri
    if campuri_lipsa:
        lista = "".join(
            f"<li>{camp}</li>" for camp in campuri_lipsa
        )

        messages.error(
            request,
            mark_safe(f"Urmatoarele campuri optionale sunt necompletate:<ul>{lista}</ul>")
        )

    return render(request, "website_magazin/modificare_date.html", {
        "formular": formular
    })

# LABORATOR 7 - TASK 1 - CERINTA 5, 6, 7 - confirmare email
def confirma_mail(request, cod):

    # utilizator = Utilizator.objects.get(cod=cod)
    # LABORATORUL 12 - ASPECT: verificare cod
    utilizator = Utilizator.objects.filter(cod=cod).first()
    if utilizator is None:
        return render(request, "website_magazin/pagina.html", {
            "titlu": "Confirmare email",
            "descriere": "Linkul de confirmare nu mai este valabil."
        }, status=400)

    # LABORATOR 7 - TASK 1 - CERINTA 7 - verificare confirmare
    if utilizator.email_confirmat:
        return render(request, "website_magazin/email_confirmat.html", {
            "deja_confirmat": True
        })

    # LABORATOR 7 - TASK 1 - CERINTA 10 - verificare expirare
    if utilizator.cod_generat_la is None or timezone.now() >= utilizator.cod_generat_la + timedelta(hours=24):
        return render(request, "website_magazin/email_confirmat.html", {
            "cod_expirat": True,
            "username_neconfirmat": utilizator.username
        })

    utilizator.email_confirmat = True
    utilizator.save()

    return render(request, "website_magazin/email_confirmat.html")


# LABORATOR 7 - TASK 1 - CERINTELE 9, 10 - retrimitere email
def retrimite_email_confirmare(request):

    if request.method == "POST":
        username = request.POST.get("username")

        try:
            utilizator = Utilizator.objects.get(username=username)

        except Utilizator.DoesNotExist:
            messages.error(request, "Utilizatorul nu exista.")
            return redirect("autentificare")

        # LABORATOR 7 - TASK 1 - CERINTA 10 - verificare expirare
        data_curenta = timezone.now()

        if (
            utilizator.cod is None
            or utilizator.cod_generat_la is None
            or data_curenta >= utilizator.cod_generat_la + timedelta(hours=24)
        ):
            caractere = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"

            utilizator.cod = "".join(
                random.choice(caractere) for i in range(16)
            )

            utilizator.cod_generat_la = data_curenta
            utilizator.save()

        trimite_email_confirmare(request, utilizator)

        messages.success(
            request,
            "Emailul de confirmare a fost retrimis."
        )

    return redirect("autentificare")

# LABORATORUL 8, TASK 1, CERINTA 5 - contorizare sesiune
def interzis(request):

    numar_403 = request.session.get("numar_403", 0) + 1
    request.session["numar_403"] = numar_403

    return HttpResponseForbidden(
        render(
            request,
            "website_magazin/403.html",
            {
                "titlu": "",
                "mesaj_personalizat": "Nu este permis accesul la resursa curenta.",
                "numar_403": numar_403,
                "N_MAX_403": settings.N_MAX_403,
            }
        )
    )

# LABORATORUL 10 - TASK 2, CERINTA 1: produse din cos
def cos_virtual(request):
    # LABORATORUL 10 - TASK 3, CERINTA 1: primire cos
    if request.method == "POST":
        return cumpara(request)
    id_uri = request.GET.getlist("id")

    if not id_uri:
        return render(request, "website_magazin/cos.html")

    produse = []

    for produs in Produs.objects.filter(id_produs__in=id_uri):
        produse.append({
            "id": produs.id_produs,
            "nume": produs.nume,
            "pret": int(produs.pret * 100),
            "stoc": produs.stoc,

            # LABORATORUL 10 - TASK 2, CERINTA 5: link produs
            "url": produs.get_absolute_url()
        })

    return HttpResponse(json.dumps(produse), content_type="application/json")

# LABORATORUL 10 - TASK 3, CERINTA 2: salvare comanda
@transaction.atomic
def cumpara(request):
    client = request.user

    if not client.is_authenticated or not client.email:
        return HttpResponse("Autentifica-te cu un cont cu e-mail.", status=403)

    try:
        cos = json.loads(request.body)
    except ValueError:
        return HttpResponse("Cos invalid.", status=400)

    if not isinstance(cos, dict) or not cos:
        return HttpResponse("Cos gol sau invalid.", status=400)

    for cheie, cantitate in cos.items():
        if not re.fullmatch(r"[1-9][0-9]{0,9}", cheie) or type(cantitate) is not int or cantitate < 1:
            return HttpResponse("Produs sau cantitate invalida.", status=400)

    produse = Produs.objects.filter(id_produs__in=cos.keys())

    if len(produse) != len(cos):
        return HttpResponse("Un produs nu mai exista.", status=400)

    linii = []
    numar = 0
    total = 0

    for produs in produse:
        cantitate = cos[str(produs.id_produs)]

        if cantitate > produs.stoc:
            return HttpResponse(f"Stoc insuficient pentru {produs.nume}.", status=400)

        # LABORATORUL 10 - TASK 3, CERINTA 4: date produs
        subtotal = produs.pret * cantitate

        linii.append({
            "produs": produs,
            "cantitate": cantitate,
            "subtotal": subtotal,
            "url": request.build_absolute_uri(produs.get_absolute_url()),
            "imagine": (settings.MEDIA_ROOT / produs.imagine.name).as_uri() if produs.imagine else ""
        })

        # LABORATORUL 10 - TASK 3, CERINTA 5: calcul totaluri
        numar += cantitate
        total += subtotal

    # LABORATORUL 10 - TASK 3, CERINTA 2: inregistrare produse
    comanda = Comanda.objects.create(
        utilizator=client,
        prin_curier=False,
        status="inregistrata"
    )

    for linie in linii:
        DetaliuComanda.objects.create(
            comanda=comanda,
            produs=linie["produs"],
            cantitate=linie["cantitate"]
        )

    # LABORATORUL 10 - TASK 3, CERINTA 6: date factura
    continut = render_to_string("website_magazin/factura.html", {
        "comanda": comanda,
        "client": client,
        "administrator": settings.ADMINS[1],
        "linii": linii,
        "numar": numar,
        "total": total
    })

    # LABORATORUL 10 - TASK 3, CERINTA 3: generare pdf
    pdf = HTML(string=continut).write_pdf()

    # LABORATORUL 10 - TASK 3, CERINTA 8: salvare factura
    folder = settings.BASE_DIR / "temporar-facturi" / client.username

    if folder.resolve().parent != (settings.BASE_DIR / "temporar-facturi").resolve():
        raise ValueError("Director invalid.")

    folder.mkdir(parents=True, exist_ok=True)

    fisier = folder / f"factura-{int(comanda.data_inregistrare.timestamp())}.pdf"

    with fisier.open("xb") as destinatie:
        destinatie.write(pdf)

    # LABORATORUL 10 - TASK 3, CERINTA 3: trimitere factura
    email = EmailMultiAlternatives(
        subject="Factura KomfortSchuhe",
        body="Gasesti factura comenzii tale in atasament.",
        from_email=settings.DEFAULT_FROM_EMAIL,
        to=[client.email]
    )

    email.attach(fisier.name, pdf, "application/pdf")

    try:
        if not email.send():
            raise RuntimeError("Factura nu a fost trimisa.")
    except Exception:
        fisier.unlink()
        raise

    return HttpResponse("{}", content_type="application/json")


# LABORATORUL 11 - TASK 2, CERINTA 3: acordare nota
def acorda_nota(request, id_produs):

    if not request.user.is_authenticated:
        return redirect("autentificare")

    # LABORATORUL 11 - TASK 2, CERINTA 3: preluare nota
    nota = request.GET.get("nota")

    # LABORATORUL 11 - TASK 2, CERINTA 4: validare nota
    if nota not in ["1", "2", "3", "4", "5"]:
        # LABORATORUL 12 - ASPECT: nota invalida
        return render(request, "website_magazin/pagina.html", {
            "titlu": "Acordare nota",
            "descriere": "Nota invalida."
        }, status=400)

    # LABORATORUL 11 - TASK 2, CERINTA 5: verificare cumparare
    detalii = DetaliuComanda.objects.filter(
        comanda__utilizator=request.user,
        produs_id=id_produs
    )

    if not detalii.exists():
        # LABORATORUL 12 - ASPECT: produs necumparat
        return render(request, "website_magazin/pagina.html", {
            "titlu": "Acordare nota",
            "descriere": "Nu ati cumparat acest produs."
        }, status=403)

    # LABORATORUL 11 - TASK 2, CERINTA 5: salvare nota
    obiect_nota, creat = Nota.objects.get_or_create(
        utilizator=request.user,
        produs_id=id_produs,
        defaults={"nota": int(nota)}
    )

    if not creat:
        # LABORATORUL 12 - ASPECT: nota existenta
        return render(request, "website_magazin/pagina.html", {
            "titlu": "Acordare nota",
            "descriere": "Ati acordat deja o nota acestui produs."
        })

    # LABORATORUL 11 - TASK 2, CERINTA 6: oprire notificari
    detalii.update(data_feedback=None)

    # LABORATORUL 12 - ASPECT: confirmare nota
    return render(request, "website_magazin/pagina.html", {
        "titlu": "Acordare nota",
        "descriere": "Multumim pentru nota acordata!"
    })
