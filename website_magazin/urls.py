from django.urls import path, re_path # re_path la LABORATORUL 2 - TASK 1, CERINTA 5
from . import views


# LABORATORUL 1 - CERINTA 2: Rutele paginilor
urlpatterns = [
    path("", views.index, name="index"),
    # LABORATORUL 8, TASK 1 - ruta testare 403
    path("interzis", views.interzis, name="interzis"),
    # LABORATORUL 4 - TASK ADMIN, CERINTA 8: Ruta principala magazin
    path("magazin/", views.index, name="magazin_index"),
    path("info", views.info, name="info"),
    # LABORATORUL 2 - TASK 1, CERINTA 1: Ruta pentru pagina jurnalului de accesari
    path("log", views.log, name="log"),
    # LABORATORUL 2 - TASK 1, CERINTA 5: Ruta pentru paginile istoric si despre
    path("istoric", views.istoric, name="istoric"),
    # LABORATORUL 11 - TASK 8: mutare ruta
    # path("despre", views.despre, name="despre"),
    # LABORATORUL 2 - TASK 1, CERINTA 5: Ruta pentru accesari individuale
    re_path(r"^accesare(?P<id>\d+)$", views.detalii_accesare, name="detalii_accesare"),
    # LABORATORUL 2 - TASK 2, CERINTA 4: Rutele paginilor din documentatie
    # path("produse", views.pagina_in_constructie, name="produse"),
    # LABORATORUL 4 - TASK QUERYSETS, CERINTA 1: Ruta pentru afisarea produselor
    path("produse", views.produse, name="produse"),
    # LABORATORUL 4 - TASK QUERYSETS, CERINTA 7: Ruta dinamica pentru paginile categoriilor
    path("categorii/<str:nume_categorie>", views.produse, name="categorii"),
    # LABORATORUL 4 - TASK QUERYSETS, CERINTA 2: Ruta produsului individual
    path("produs/<int:id_produs>", views.detalii_produs, name="detalii_produs"), #ruta dinamica
    # path("contact", views.pagina_in_constructie, name="contact"),
    # LABORATORUL 5 - TASK 3, CERINTA 1: ruta contact
    path("contact", views.contact, name="contact"),
    # LABORATORUL 5 - TASK 3, CERINTA 5.e: ruta mesaje
    path("mesaje", views.mesaje, name="mesaje"),
    # LABORATORUL 10 - TASK 2, CERINTA 1: ruta cos
    path("cos_virtual", views.cos_virtual, name="cos_virtual"),
    path("ghid_marimi", views.pagina_in_constructie, name="ghid_marimi"),
    path("livrare_retururi", views.pagina_in_constructie, name="livrare_retururi"),
    # LABORATORUL 5 - TASK 4, CERINTA 1: ruta adaugare produs
    path("adaugare_produs", views.adaugare_produs, name="adaugare_produs"),
    # LABORATORUL 6 - TASK 2, CERINTA 3: ruta inregistrare
    path("inregistrare", views.inregistrare, name="inregistrare"),
    # LABORATORUL 6 - TASK 2, CERINTA 4: rutele autentificare si logout
    path("autentificare", views.autentificare, name="autentificare"),
    path("deconectare", views.deconectare, name="deconectare"),
    # LABORATORUL 6 - TASK 2, CERINTA 5: ruta profil
    path("profil", views.profil, name="profil"),
    # LABORATORUL 6 - TASK 2, CERINTA 5: ruta schimbare parola
    path("schimba_parola", views.schimba_parola, name="schimba_parola"),
    # LABORATORUL 6 - TASK 2, CERINTA 5: ruta modificare date
    path("modificare_date", views.modificare_date, name="modificare_date"),
    # LABORATORUL 7 - TASK 1 - CERINTA 5 - ruta confirmare
    path("confirma_mail/<str:cod>/", views.confirma_mail, name="confirma_mail"),
    # LABORATOR 7 - TASK 1 - CERINTA 9 - ruta retrimitere email
    path("retrimite_email_confirmare/", views.retrimite_email_confirmare, name="retrimite_email_confirmare"),
    # LABORATOR 7 - TASK 3 - CERINTA 1.5: ruta solicitare deblocare
    path("solicita_deblocare/", views.solicita_deblocare, name="solicita_deblocare"),
    # LABORATOR 7 - TASK 3 - CERINTA 1.7: ruta confirmare deblocare
    path("deblocheaza_cont/<str:cod>/", views.deblocheaza_cont, name="deblocheaza_cont"),
    # LABORATOR 7 - TASK 2 - CERINTA 7: ruta pagina promotii
    path("promotii", views.promotii, name="promotii"),
    # LABORATORUL 8, TASK 3, CERINTA 3 - ruta accesare oferta
    path("accesare_oferta", views.accesare_oferta, name="accesare_oferta"),
    # LABORATORUL 8, TASK 3, CERINTA 5 - ruta pagina oferta
    path("oferta", views.oferta, name="oferta"),
    # LABORATORUL 11 - TASK 2, CERINTA 3: ruta nota
    path("nota/<int:id_produs>/", views.acorda_nota, name="acorda_nota"),
]
