from django.shortcuts import render
# LABORATORUL 1 - CERINTA 2, 3: Raspunsuri HTTP
from django.http import HttpResponse
# LABORATORUL 1 - CERINTA 3, 4: Data si ora
from datetime import datetime
# LABORATORUL 1 - CERINTA 6: Parsare URL
from urllib.parse import urlparse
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



# LABORATORUL 1 - CERINTA 7: Liste mutate din cerinta 3
zile = ["Luni", "Marti", "Miercuri", "Joi", "Vineri", "Sambata", "Duminica"]
luni = ["Ianuarie", "Februarie", "Martie", "Aprilie", "Mai", "Iunie", "Iulie", "August", "Septembrie", "Octombrie", "Noiembrie", "Decembrie"]

# LABORATORUL 2 - TASK 1, CERINTA 1: Lista pentru memorarea accesarilor
accesari = []


# LABORATORUL 1 - CERINTA 4: Clasa Accesare
class Accesare:
    id_curent = 0

    def __init__(self, url, ip_client, parametri=None):

        Accesare.id_curent += 1
        self.id = Accesare.id_curent

        self.url = url
        self.ip_client = ip_client

        if parametri is None:
            parametri = {}

        self.parametri = parametri
        self.data = datetime.now()

    # LABORATORUL 1 - CERINTA 5: Lista parametrilor
    def lista_parametri(self):
        return list(self.parametri.items())

    #LABORATORUL 1 - CERINTA 6: URL complet
    def string_url(self):
        return self.url
    # LABORATORUL 1 - CERINTA 6: Pagina accesata
    def pagina(self):
        return urlparse(self.url).path

    # LABORATORUL 1 - CERINTA 7: Calculare data accesarii

    # LABORATORUL 1 - CERINTA 7: Varianta initiala
    # def calculeaza_data(self, format="%A, %d %B %Y"):
    #     nume_zi = zile[self.data.weekday()]
    #     zi = self.data.day
    #     nume_luna = luni[self.data.month-1]
    #
    #     format = format.replace("%A", nume_zi)
    #     format = format.replace("%B", nume_luna)
    #     format = format.replace("%d", str(zi))
    #
    #     return self.data.strftime(format)

    # LABORATORUL 1 - CERINTA 10: Varianta noua
    def calculeaza_data(self, format="%A, %d %B %Y", tip=""):
        nume_zi = zile[self.data.weekday()]
        zi = self.data.day
        nume_luna = luni[self.data.month-1]

        if tip == "zi":
            format_data = "%d %B %Y"
        else:
            format_data = format

        format_data = format_data.replace("%A", nume_zi)
        format_data = format_data.replace("%B", nume_luna)
        format_data = format_data.replace("%d", str(zi))

        data_formatata = self.data.strftime(format_data)
        ora_formatata = self.data.strftime("%H:%M:%S")

        if tip == "zi":
            return f"<p>{data_formatata}</p>"
        elif tip == "timp":
            return f"<p>{ora_formatata}</p>"
        else:
            return f"<p>{data_formatata} - Ora: {ora_formatata}</p>"

    # LABORATORUL 1 - CERINTA 9: Afisarea datelor unei accesari
    def __str__(self):
        return f"id: {self.id}\nip_client: {self.ip_client}\nstring_url: {self.string_url()}\npagina: {self.pagina()}\ncalculeaza_data: {self.calculeaza_data()}\nlista_parametri: {self.lista_parametri()}"

# LABORATORUL 1 - CERINTA 2: Pagina principala
def index(request):
    # LABORATORUL 1 - CERINTA 4: Crearea accesărilor
    url = request.build_absolute_uri() # LABORATORUL 1 - CERINTA 6: Obtinere URL absolut

    # LABORATORUL 1 - CERINTA 4: Varianta initiala
    # ip_client = request.META.get("REMOTE_ADDR")
    # LABORATORUL 1 - CERINTA 8: Obtinere IP prin middleware
    ip_client = request.ip_client

    parametri = request.GET.dict()
    accesare = Accesare(url, ip_client, parametri)

    # LABORATORUL 2 - TASK 1, CERINTA 1: Salvarea accesarii in lista
    accesari.append(accesare)

    # LABORATORUL 1 - CERINTA 9: Afisarea accesarii in consola
    print(accesare)

    return render(request, "website_magazin/index.html")


# LABORATORUL 1 - CERINTA 3: Data si ora
def info(request):
    # LABORATORUL 1 - CERINTA 4: Crearea accesărilor
    url = request.build_absolute_uri() # LABORATORUL 1 - CERINTA 6: Obtinere URL absolut

    # LABORATORUL 1 - CERINTA 4: Varianta initiala
    # ip_client = request.META.get("REMOTE_ADDR")
    # LABORATORUL 1 - CERINTA 8: Obtinere IP prin middleware
    ip_client = request.ip_client

    parametri = request.GET.dict()

    # LABORATORUL 1 - CERINTA 10: Preluare parametru data
    data = request.GET.get("data", "")

    accesare = Accesare(url, ip_client, parametri)

    # LABORATORUL 2 - TASK 1, CERINTA 1: Salvarea accesarii paginii info in lista
    accesari.append(accesare)

    # LABORATORUL 1 - CERINTA 9: Afisarea accesarii in consola
    print(accesare)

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

    url = request.build_absolute_uri()

    parametri = request.GET.dict()
    ip_client = request.ip_client
    accesare = Accesare(url, ip_client, parametri)
    accesari.append(accesare)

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
        continut += f"<section><h2>Numar total de accesari</h2><p>{len(accesari)}</p></section>"

    # LABORATORUL 2 - TASK 1, CERINTA 3: Detaliile accesarilor si parametrii cererii
    if request.GET.get("accesari") == "detalii":
        continut += "<ul>"

        for accesare in accesari:
            continut += f"<li>{accesare.calculeaza_data()}</li>"

        continut += "</ul>"

    continut += "<h2>Parametri</h2>"
    continut += f"<p>Numar parametri: {len(request.GET)}</p>"
    continut += f"<p>Nume parametri: {', '.join(request.GET.keys())}</p>"

    # LABORATORUL 2 - TASK 1, CERINTA 4: Afisarea accesarilor intr-un tabel HTML
    tabel = request.GET.get("tabel")

    if "tabel" in request.GET:
        if tabel == "tot":
            coloane = ["id", "url", "ip_client", "parametri", "data"]
        else:
            coloane = tabel.split(",")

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
    numar_accesari = {
    "/": 0,
    "/info": 0,
    "/log": 0,
    "/istoric": 0,
    "/despre": 0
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

    # LABORATORUL 2 - TASK 2, CERINTA 6: Afisarea jurnalului cu footer comun
    return render(request, "website_magazin/log.html", {
        "continut": continut
})

# LABORATORUL 2 - TASK 1, CERINTA 5: Paginile istoric si despre
def istoric(request):
    url = request.build_absolute_uri()
    ip_client = request.ip_client
    parametri = request.GET.dict()
    accesare = Accesare(url, ip_client, parametri)
    accesari.append(accesare)

    # LABORATORUL 2 - TASK 2, CERINTA 6: Afisarea paginii istoric cu footer comun
    return render(request, "website_magazin/pagina.html", {
        "titlu": "Istoric KomfortSchuhe",
        "descriere": "KomfortSchuhe este un magazin online de incaltaminte sport, creat pentru a oferi modele confortabile pentru femei. Aceasta pagina va prezenta evolutia si povestea magazinului."
    })


def despre(request):
    url = request.build_absolute_uri()
    ip_client = request.ip_client
    parametri = request.GET.dict()
    accesare = Accesare(url, ip_client, parametri)
    accesari.append(accesare)

    # return HttpResponse("""
    #     <h1>Despre KomfortSchuhe</h1>
    #     <p>KomfortSchuhe este un magazin online specializat in incaltaminte sport
    #     pentru femei. Ne propunem sa oferim produse care imbina
    #     confortul, functionalitatea si stilul.</p>
    # """)

    # LABORATORUL 2 - TASK 2, CERINTA 6: Afisarea paginii despre cu footer comun
    return render(request, "website_magazin/despre.html", {
        "titlu": "Despre KomfortSchuhe",
        "descriere": "KomfortSchuhe este un magazin online specializat in incaltaminte sport pentru femei. Ne propunem sa oferim produse care imbina confortul, functionalitatea si stilul."
    })

# LABORATORUL 2 - TASK 1, CERINTA 5: Afisarea detaliilor unei accesari dupa ID
def detalii_accesare(request, id):
    url = request.build_absolute_uri()
    ip_client = request.ip_client
    parametri = request.GET.dict()
    accesare = Accesare(url, ip_client, parametri)
    accesari.append(accesare)

    id = int(id)

    # LABORATORUL 2 - TASK 2, CERINTA 6: Afisarea detaliilor cu footer comun
    # for accesare in accesari:
    #     if accesare.id == id:
    #         return render(request, "website_magazin/accesare.html", {
    #             "accesare": accesare
    #         })

    for accesare in accesari:
        if accesare.id == id:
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
    url = request.build_absolute_uri()
    ip_client = request.ip_client
    parametri = request.GET.dict()
    accesare = Accesare(url, ip_client, parametri)
    accesari.append(accesare)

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
    url = request.build_absolute_uri()
    ip_client = request.ip_client
    parametri = request.GET.dict()
    accesare = Accesare(url, ip_client, parametri)
    accesari.append(accesare)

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
        categorie = Categorie.objects.get(nume=nume_categorie)
        lista_produse = lista_produse.filter(categorie=categorie)


    # LABORATORUL 5 - TASK 2, CERINTA 1: preluare date formular
    date_formular = request.GET.copy()

    # LABORATORUL 5 - TASK 2, CERINTA 10: valori implicite
    date_formular.setdefault("produse_pe_pagina", str(settings.PROD_PER_PAG))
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

    # LABORATORUL 5 - TASK 2, CERINTA 7, 8: afisare implicita
    produse_pe_pagina = settings.PROD_PER_PAG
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

        # LABORATORUL 5 - TASK 2, CERINTA 7: numar produse pagina
        produse_pe_pagina = int(
            date["produse_pe_pagina"] or settings.PROD_PER_PAG
        )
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
    url = request.build_absolute_uri()
    ip_client = request.ip_client
    parametri = request.GET.dict()
    accesare = Accesare(url, ip_client, parametri)
    accesari.append(accesare)

    # produs = Produs.objects.get(id_produs=id_produs)
    # Produse inexistente
    try:
        produs = Produs.objects.get(id_produs=id_produs)
    except Produs.DoesNotExist:
        return render(request, "website_magazin/eroare_produs.html", status=404)

    # return render(request, "website_magazin/produs.html", {
    #     "produs": produs

    # 3 produse din acceasi categorie
    K = 3
    produse_similare = Produs.objects.filter(
        categorie=produs.categorie
    ).exclude(
        id_produs=produs.id_produs
    ).order_by('?')[:K]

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
    url = request.build_absolute_uri()
    ip_client = request.ip_client
    parametri = request.GET.dict()
    accesare = Accesare(url, ip_client, parametri)
    accesari.append(accesare)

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

# LABORATORUL 5 - TASK 3, CERINTA 5.e: afisare mesaje
def mesaje(request):
    url = request.build_absolute_uri()
    ip_client = request.ip_client
    parametri = request.GET.dict()
    accesare = Accesare(url, ip_client, parametri)
    accesari.append(accesare)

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

    # LABORATORUL 1 - CERINTA 4: inregistrare accesare
    url = request.build_absolute_uri()
    ip_client = request.ip_client
    parametri = request.GET.dict()
    accesare = Accesare(url, ip_client, parametri)
    accesari.append(accesare)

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
            produs.save()

            return redirect("adaugare_produs")

    else:
        formular = AdaugareProdusForm()

    return render(request, "website_magazin/adaugare_produs.html", {
        "formular": formular
    })

# LABORATORUL 6 - TASK 2 - CERINTA 3: view inregistrare utilizator
def inregistrare(request):

    if request.method == "POST":
        formular = InregistrareForm(request.POST)

        if formular.is_valid():
            formular.save()
            return redirect("autentificare")

    else:
        formular = InregistrareForm()

    return render(request, "website_magazin/inregistrare.html", {
        "formular": formular
    })

# LABORATORUL 6 - TASK 2, CERINTA 4: view autentificare
def autentificare(request):

    if request.method == "POST":
        formular = AutentificareForm(request, data=request.POST)

        if formular.is_valid():
            utilizator = formular.get_user()
            login(request, utilizator)

            # LABORATORUL 6 - TASK 2, CERINTA 4: durata sesiune
            if formular.cleaned_data["ramane_logat"]:
                request.session.set_expiry(86400)
            else:
                request.session.set_expiry(0)

            return redirect("profil")

    else:
        formular = AutentificareForm(request)

    return render(request, "website_magazin/autentificare.html", {
        "formular": formular
    })

# LABORATORUL 6 - TASK 2, CERINTA 4: view deconectare
def deconectare(request):
    logout(request)
    return redirect("/")

# LABORATORUL 6 - TASK 2, CERINTA 5: view profil
def profil(request):

    if not request.user.is_authenticated:
        return redirect("autentificare")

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

        if formular.is_valid():
            formular.save()
            return redirect("profil")

    else:
        formular = ModificareDateForm(instance=request.user)

    return render(request, "website_magazin/modificare_date.html", {
        "formular": formular
    })
