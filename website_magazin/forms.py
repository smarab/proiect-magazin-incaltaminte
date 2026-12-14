# LABORATORUL 5 - TASK 2, CERINTA 1: import formulare Django
from django import forms
# LABORATORUL 5 - TASK 2, CERINTA 1, 6: import modele
from .models import Produs, Categorie, Brand, Colectie, Material
# LABORATORUL 5 - TASK 2, CERINTA 7: import setari
from django.conf import settings
# LABORATORUL 5 - TASK 3, CERINTA 1.G: import modele
from .models import Departament, TipMesaj
# LABORATORUL 5 - TASK 3, CERINTA 2.a, 2.d: import data
from datetime import date
# LABORATORUL 5 - TASK 3, CERINTA 2.b, 2.d, 2.i: expresii regulate
import re
# LABORATORUL 6 - TASK 2 - CERINTA 3, 4: import formular utilizator & modele utilizator profil, import formular autentificare
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import Utilizator, Profil

# LABORATORUL 5 - TASK 2, CERINTA 1: formular filtrare produse
class FiltrareProduseForm(forms.Form):
    # LABORATORUL 5 - TASK 2, CERINTA 1: filtre text numerice
    id_produs = forms.IntegerField(
        required=False,
        label="ID produs"
    )

    nume = forms.CharField(
        required=False,
        label="Nume produs"
    )

    descriere = forms.CharField(
        required=False,
        label="Descriere"
    )

    culoare = forms.CharField(
        required=False,
        label="Culoare"
    )

    marimi_disponibile = forms.IntegerField(
        required=False,
        label="Marime"
    )

    taguri = forms.CharField(
        required=False,
        label="Tag"
    )

    # LABORATORUL 5 - TASK 2, CERINTA 1, 5: filtre pret stoc
    pret_min = forms.DecimalField(
        required=False,
        label="Pret minim",
        min_value=0,
        error_messages={
            "min_value": "Pretul minim nu poate fi negativ.",
            "invalid": "Introduceti un pret minim valid."
        }
    )

    pret_max = forms.DecimalField(
        required=False,
        label="Pret maxim",
        min_value=0,
        error_messages={
            "min_value": "Pretul maxim nu poate fi negativ.",
            "invalid": "Introduceti un pret maxim valid."
        }
    )

    stoc = forms.IntegerField(
        required=False,
        label="Stoc",
        min_value=0,
        error_messages={
            "min_value": "Stocul nu poate fi negativ.",
            "invalid": "Introduceti un numar intreg valid pentru stoc."
        }
    )

    # LABORATORUL 5 - TASK 2, CERINTA 4: filtre cu optiuni
    tip_inchidere = forms.ChoiceField(
        required=False,
        label="Tip inchidere",
        choices=[("", "Toate")] + Produs.TIPURI_INCHIDERE
    )

    impermeabil = forms.ChoiceField(
        required=False,
        label="Impermeabil",
        choices=[
            ("", "Toate"),
            ("da", "Da"),
            ("nu", "Nu")
        ]
    )

    imagine = forms.ChoiceField(
        required=False,
        label="Imagine",
        choices=[
            ("", "Toate"),
            ("da", "Cu imagine"),
            ("nu", "Fara imagine")
        ]
    )

    # LABORATORUL 5 - TASK 2, CERINTA 4: widgeturi pentru date
    data_lansare = forms.DateField(
        required=False,
        label="Data lansarii",
        widget=forms.DateInput(attrs={"type": "date"})
    )

    data_adaugare = forms.DateTimeField(
        required=False,
        label="Adaugat incepand cu",
        widget=forms.DateTimeInput(
            attrs={"type": "datetime-local"},
            format="%Y-%m-%dT%H:%M"
        )
    )

    # LABORATORUL 5 - TASK 2, CERINTA 1, 6: filtre chei externe
    categorie = forms.ModelChoiceField(
        queryset=Categorie.objects.all(),
        required=False,
        empty_label="Toate",
        label="Categorie"
    )

    brand = forms.ModelChoiceField(
        queryset=Brand.objects.all(),
        required=False,
        empty_label="Toate",
        label="Brand"
    )

    colectie = forms.ModelChoiceField(
        queryset=Colectie.objects.all(),
        required=False,
        empty_label="Toate",
        label="Colectie"
    )

    # LABORATORUL 5 - TASK 2, CERINTA 1: filtru materiale
    materiale = forms.ModelChoiceField(
        queryset=Material.objects.all(),
        required=False,
        empty_label="Toate",
        label="Material"
    )

    # LABORATORUL 5 - TASK 2, CERINTA 7: optiuni paginare
    produse_pe_pagina = forms.ChoiceField(
        required=False,
        label="Produse pe pagina",
        initial=str(settings.PROD_PER_PAG),
        choices=[
            ("6", "6"),
            ("12", "12"),
            ("18", "18"),
            ("24", "24")
        ]
    )

    # LABORATORUL 5 - TASK 2, CERINTA 8: optiuni coloane
    nr_coloane = forms.ChoiceField(
        required=False,
        label="Numar de coloane",
        initial="3",
        choices=[
            ("1", "1"),
            ("2", "2"),
            ("3", "3")
        ]
    )

# LABORATORUL 5 - TASK 3, CERINTA 2.a: calcul varsta
def calculeaza_varsta(data_nasterii):
    azi = date.today()

    luni = (azi.year - data_nasterii.year) * 12
    luni += azi.month - data_nasterii.month

    if azi.day < data_nasterii.day:
        luni -= 1

    return luni // 12, luni % 12

# LABORATORUL 5 - TASK 3, CERINTA 2.b: validare linkuri
def valideaza_fara_linkuri(text):
    if re.search(r"(^|[\W_])https?://", text, re.IGNORECASE):
        raise forms.ValidationError(
            "Textul nu poate contine linkuri."
        )

    if re.search(r"[^\W_]+(\.[^\W_]+){2,}", text):
        raise forms.ValidationError(
            "Textul nu poate contine mai mult de doua cuvinte separate prin puncte, fara spatii."
        )

# LABORATORUL 5 - TASK 3, CERINTA 2.f: validare text
def valideaza_text(text):
    if not text:
        return

    if not text[0].isupper():
        raise forms.ValidationError(
            "Textul trebuie sa inceapa cu litera mare."
        )

    for caracter in text:
        if not caracter.isalpha() and caracter not in " -":
            raise forms.ValidationError(
                "Textul poate contine doar litere, spatii si cratime."
            )

# LABORATORUL 5 - TASK 3, CERINTA 2.g: validare majuscule
def valideaza_majuscule(text):
    for i in range(len(text)):
        if text[i] in " -":
            if i + 1 == len(text) or not text[i + 1].isupper():
                raise forms.ValidationError(
                    "Dupa spatiu sau cratima trebuie sa urmeze o litera mare."
                )

# LABORATORUL 5 - TASK 3, CERINTA 3.c, 4.d: preluare prag minim din baza de date
def minim_zile_pentru_tip(tip_mesaj):
    return tip_mesaj.minim_zile_asteptare

# LABORATORUL 5 - TASK 3, CERINTA 1: formular contact
class ContactForm(forms.Form):
    # LABORATORUL 5 - TASK 3, CERINTA 1.a: nume prenume
    # LABORATORUL 5 - TASK 3, CERINTA 2.f, 2.g: validare nume
    nume = forms.CharField(
        label="Nume",
        required=True,
        max_length=10,
        validators=[valideaza_text, valideaza_majuscule],
        error_messages={
            "required": "Numele este obligatoriu.",
            "max_length": "Numele poate avea maximum 10 caractere."
        }
    )

    # LABORATORUL 5 - TASK 3, CERINTA 2.f, 2.g: validare prenume
    prenume = forms.CharField(
        label="Prenume",
        required=False,
        max_length=30,
        help_text="Prenumele pot fi separate prin spatiu sau liniuta.",
        validators=[valideaza_text, valideaza_majuscule],
        error_messages={
            "max_length": "Prenumele poate avea maximum 30 de caractere."
        }
    )

    # LABORATORUL 5 - TASK 3, CERINTA 1.b: camp CNP
    cnp = forms.CharField(
        label="CNP",
        required=False,
        min_length=13,
        max_length=13,
        # LABORATORUL 5 - TASK 3, CERINTA 2.d: mesaje personalizate
        error_messages={
            "min_length": "CNP-ul trebuie sa contina exact 13 caractere.",
            "max_length": "CNP-ul trebuie sa contina exact 13 caractere."
        }
    )

    # LABORATORUL 5 - TASK 3, CERINTA 1.C: data nasterii
    data_nasterii = forms.DateField(
        label="Data nasterii",
        required=True,
        widget=forms.DateInput(
            attrs={"type": "date"},
            format="%Y-%m-%d"
        ),
        # LABORATORUL 5 - TASK 3, CERINTA 2.a: mesaje personalizate
        error_messages={
            "required": "Data nasterii este obligatorie.",
            "invalid": "Introduceti o data de nastere valida."
        }
    )

    # LABORATORUL 5 - TASK 3, CERINTA 1.D: campuri email
    email = forms.EmailField(
        label="E-mail",
        required=True,
        # LABORATORUL 5 - TASK 3, CERINTA 2.e: mesaje personalizate
        error_messages={
            "required": "Adresa de e-mail este obligatorie.",
            "invalid": "Introduceti o adresa de e-mail valida."
        }
    )

    confirmare_email = forms.EmailField(
        label="Confirmare e-mail",
        required=True,
        # LABORATORUL 5 - TASK 3, CERINTA 2.e: mesaje personalizate
        error_messages={
            "required": "Confirmarea adresei de e-mail este obligatorie.",
            "invalid": "Introduceti o adresa de e-mail valida pentru confirmare."
        }
    )

    # LABORATORUL 5 - TASK 3, CERINTA 1.E: camp telefon
    telefon = forms.CharField(
        label="Telefon",
        required=False,
        help_text="Introduceti numarul cu prefixul tarii, de exemplu +40712345678.",
        widget=forms.TextInput(attrs={"type": "tel"})
    )

    # LABORATORUL 5 - TASK 3, CERINTA 1.F: tip mesaj
    tip_mesaj = forms.ModelChoiceField(
        queryset=TipMesaj.objects.all(),
        label="Tip mesaj",
        required=True,
        empty_label="neselectat",
        # LABORATORUL 5 - TASK 3, CERINTA 2.c: mesaje personalizate
        error_messages={
            "required": "Selectati un tip de mesaj.",
            "invalid_choice": "Tipul de mesaj selectat nu este valid."
        }
    )

    # LABORATORUL 5 - TASK 3, CERINTA 1.G: departament destinatie
    departament = forms.ModelChoiceField(
        queryset=Departament.objects.all(),
        label="Departament destinatie",
        required=True,
        empty_label="neselectat",
        # LABORATORUL 5 - TASK 3, CERINTA 2.c: mesaje personalizate
        error_messages={
            "required": "Selectati un departament.",
            "invalid_choice": "Departamentul selectat nu este valid."
        }
    )

    # LABORATORUL 5 - TASK 3, CERINTA 1.H: subiect mesaj
    subiect = forms.CharField(
        label="Subiect",
        required=True,
        max_length=100,
        # LABORATORUL 5 - TASK 3, CERINTA 2.b, 2.f: mesaje personalizate
        error_messages={
            "required": "Subiectul este obligatoriu.",
            "max_length": "Subiectul poate avea maximum 100 de caractere."
        }
    )

    # LABORATORUL 5 - TASK 3, CERINTA 1.i: zile asteptare
    minim_zile_asteptare = forms.IntegerField(
        label="Pentru review-uri/cereri minimul de zile de asteptare trebuie setat de la 4 incolo iar pentru cereri/intrebari de la 2 incolo. Maximul e 30.",
        required=True,
        min_value=0,
        max_value=30,
        # LABORATORUL 5 - TASK 3, CERINTA 3.c: mesaje personalizate
        error_messages={
            "required": "Numarul de zile de asteptare este obligatoriu.",
            "invalid": "Introduceti un numar intreg valid pentru zilele de asteptare.",
            "min_value": "Numarul de zile de asteptare nu poate fi negativ.",
            "max_value": "Numarul de zile de asteptare nu poate depasi 30."
        }
    )

    # LABORATORUL 5 - TASK 3, CERINTA 1.J: continut mesaj
    mesaj = forms.CharField(
        label="Mesaj (Va rugam sa va semnati la finalul mesajului)",
        required=True,
        widget=forms.Textarea,
        # LABORATORUL 5 - TASK 3, CERINTA 2.b: mesaj personalizat
        error_messages={
            "required": "Mesajul este obligatoriu."
        }
    )

    # LABORATORUL 5 - TASK 3, CERINTA 1.K: imagini asociate
    imagine1 = forms.ImageField(
        label="Imagine 1",
        required=False,
        error_messages={
            "required": "Imaginea 1 este optionala.",
            "invalid": "Fisierul pentru imaginea 1 nu este valid.",
            "missing": "Nu a fost incarcat niciun fisier pentru imaginea 1.",
            "empty": "Imaginea 1 nu poate fi goala.",
            "max_length": "Numele fisierului pentru imaginea 1 este prea lung.",
            "contradiction": "Nu puteti incarca imaginea 1 si solicita stergerea ei simultan.",
            "invalid_image": "Fisierul incarcat pentru imaginea 1 nu este o imagine valida."
        }
    )

    imagine2 = forms.ImageField(
        label="Imagine 2",
        required=False,
        error_messages={
            "required": "Imaginea 2 este optionala.",
            "invalid": "Fisierul pentru imaginea 2 nu este valid.",
            "missing": "Nu a fost incarcat niciun fisier pentru imaginea 2.",
            "empty": "Imaginea 2 nu poate fi goala.",
            "max_length": "Numele fisierului pentru imaginea 2 este prea lung.",
            "contradiction": "Nu puteti incarca imaginea 2 si solicita stergerea ei simultan.",
            "invalid_image": "Fisierul incarcat pentru imaginea 2 nu este o imagine valida."
        }
    )

    imagine3 = forms.ImageField(
        label="Imagine 3",
        required=False,
        error_messages={
            "required": "Imaginea 3 este optionala.",
            "invalid": "Fisierul pentru imaginea 3 nu este valid.",
            "missing": "Nu a fost incarcat niciun fisier pentru imaginea 3.",
            "empty": "Imaginea 3 nu poate fi goala.",
            "max_length": "Numele fisierului pentru imaginea 3 este prea lung.",
            "contradiction": "Nu puteti incarca imaginea 3 si solicita stergerea ei simultan.",
            "invalid_image": "Fisierul incarcat pentru imaginea 3 nu este o imagine valida."
        }
    )

    # LABORATORUL 5 - TASK 3, CERINTA 1.L: acord GDPR
    acord_gdpr = forms.BooleanField(
        label="Sunt de acord cu prelucrarea datelor cu caracter personal (GDPR)",
        required=False,
        initial=False,
        # LABORATORUL 5 - TASK 3, CERINTA 2.h: mesaj personalizat
        error_messages={
            "required": "Trebuie sa acceptati prelucrarea datelor cu caracter personal."
        }
    )

    # LABORATORUL 5 - TASK 3, CERINTA 1.M: cod cerere
    cod_cerere = forms.CharField(
        required=True,
        widget=forms.HiddenInput,
        # LABORATORUL 5 - TASK 3, CERINTA 2.i: mesaj personalizat
        error_messages={
            "required": "Codul cererii este obligatoriu."
        }
    )

    # LABORATORUL 5 - TASK 3, CERINTA 2.a: validare varsta
    def clean_data_nasterii(self):
        data_nasterii = self.cleaned_data["data_nasterii"]

        ani, luni = calculeaza_varsta(data_nasterii)

        if ani < 18:
            raise forms.ValidationError(
                "Expeditorul trebuie sa aiba cel putin 18 ani."
            )

        return data_nasterii

    # LABORATORUL 5 - TASK 3, CERINTA 2.b: validare mesaj
    def clean_mesaj(self):
        mesaj = self.cleaned_data["mesaj"]

        valideaza_fara_linkuri(mesaj)

        cuvinte = re.findall(r"[^\W_]+", mesaj)

        if len(cuvinte) < 5 or len(cuvinte) > 100:
            raise forms.ValidationError(
                "Mesajul trebuie sa contina intre 5 si 100 de cuvinte."
            )

        for cuvant in cuvinte:
            if len(cuvant) > 15:
                raise forms.ValidationError(
                    "Niciun cuvant din mesaj nu poate depasi 15 caractere."
                )

        return mesaj

    # LABORATORUL 5 - TASK 3, CERINTA 2.b, 2.f: validare subiect
    def clean_subiect(self):
        subiect = self.cleaned_data["subiect"]

        valideaza_fara_linkuri(subiect)
        valideaza_text(subiect)

        return subiect

    # LABORATORUL 5 - TASK 3, CERINTA 2.c: validare tip
    def clean_tip_mesaj(self):
        tip_mesaj = self.cleaned_data["tip_mesaj"]

        if not tip_mesaj or tip_mesaj.nume == "neselectat":
            raise forms.ValidationError(
                "Selectati un tip de mesaj valid."
            )

        return tip_mesaj

    # LABORATORUL 5 - TASK 3, CERINTA 2.c: validare departament
    def clean_departament(self):
        departament = self.cleaned_data["departament"]

        if not departament or departament.nume == "neselectat":
            raise forms.ValidationError(
                "Selectati un departament valid."
            )

        return departament

    # LABORATORUL 5 - TASK 3, CERINTA 2.d: validare CNP
    def clean_cnp(self):
        cnp = self.cleaned_data["cnp"]

        if not cnp:
            return cnp

        if not re.search(r"^[0-9]{13}$", cnp):
            raise forms.ValidationError(
                "CNP-ul trebuie sa contina exact 13 cifre."
            )

        if cnp[0] not in "1256":
            raise forms.ValidationError(
                "CNP-ul trebuie sa inceapa cu 1, 2, 5 sau 6."
            )

        an = int(cnp[1:3])
        luna = int(cnp[3:5])
        zi = int(cnp[5:7])

        if cnp[0] in "12":
            an += 1900
        else:
            an += 2000

        try:
            date(an, luna, zi)
        except ValueError:
            raise forms.ValidationError(
                "CNP-ul nu contine o data de nastere valida."
            )

        return cnp

    # LABORATORUL 5 - TASK 3, CERINTA 2.e: validare email
    def clean_email(self):
        email = self.cleaned_data["email"]

        domeniu = email.rsplit("@", 1)[1].lower()

        if domeniu in ["guerillamail.com", "yopmail.com"]:
            raise forms.ValidationError(
                "Nu sunt permise adresele de e-mail temporare."
            )

        return email

    # LABORATORUL 5 - TASK 3, CERINTA 2.h: validare GDPR
    def clean_acord_gdpr(self):
        acord_gdpr = self.cleaned_data["acord_gdpr"]

        if not acord_gdpr:
            raise forms.ValidationError(
                "Trebuie sa acceptati prelucrarea datelor cu caracter personal."
            )

        return acord_gdpr

    # LABORATORUL 5 - TASK 3, CERINTA 2.i: validare cod
    def clean_cod_cerere(self):
        cod_cerere = self.cleaned_data["cod_cerere"]

        if not re.search(r"^KS-[1-9][0-9]{5}-C$", cod_cerere):
            raise forms.ValidationError(
                "Codul cererii nu este valid."
            )

        return cod_cerere

    # LABORATORUL 5 - TASK 3, CERINTA 3: validari generale
    def clean(self):
        cleaned_data = super().clean()

        # LABORATORUL 5 - TASK 3, CERINTA 3.a: confirmare email
        email = cleaned_data.get("email")
        confirmare_email = cleaned_data.get("confirmare_email")

        if email and confirmare_email and email != confirmare_email:
            raise forms.ValidationError(
                "Adresele de email nu coincid."
            )

        # LABORATORUL 5 - TASK 3, CERINTA 3.b: validare semnatura
        nume = cleaned_data.get("nume")
        mesaj = cleaned_data.get("mesaj")

        if nume and mesaj:
            mesaj_final = re.sub(r"[^\w-]+$", "", mesaj.rstrip())

            if not re.search(rf"(?<!\w){re.escape(nume)}$", mesaj_final):
                raise forms.ValidationError(
                    "Mesajul trebuie sa se termine cu numele utilizatorului."
                )

        # # LABORATORUL 5 - TASK 3, CERINTA 3.c: validare zile asteptare
        # tip_mesaj = cleaned_data.get("tip_mesaj")
        # minim_zile_asteptare = cleaned_data.get("minim_zile_asteptare")

        # if tip_mesaj and minim_zile_asteptare is not None:

        #     if tip_mesaj.nume in ["review", "cerere"] and minim_zile_asteptare < 4:
        #         raise forms.ValidationError(
        #             "Pentru review-uri si cereri, minimul de zile de asteptare este 4."
        #         )

        #     if tip_mesaj.nume in ["reclamatie", "intrebare"] and minim_zile_asteptare < 2:
        #         raise forms.ValidationError(
        #             "Pentru reclamatii si intrebari, minimul de zile de asteptare este 2."
        #         )

        # LABORATORUL 5 - TASK 3, CERINTA 3.c: validare zile asteptare
        tip_mesaj = cleaned_data.get("tip_mesaj")
        minim_zile_asteptare = cleaned_data.get("minim_zile_asteptare")

        if tip_mesaj and minim_zile_asteptare is not None:
            minim_cerut = minim_zile_pentru_tip(tip_mesaj)

            if minim_zile_asteptare < minim_cerut:
                raise forms.ValidationError(
                    f"Pentru tipul de mesaj '{tip_mesaj.nume}', minimul de zile de asteptare este {minim_cerut}."
                )

        # LABORATORUL 5 - TASK 3, CERINTA 3.d: validare data CNP
        cnp = cleaned_data.get("cnp")
        data_nasterii = cleaned_data.get("data_nasterii")

        if cnp and data_nasterii:
            if cnp[0] in "12":
                secol = 1900
            else:
                secol = 2000

            data_cnp = date(
                secol + int(cnp[1:3]),
                int(cnp[3:5]),
                int(cnp[5:7])
            )

            if data_cnp != data_nasterii:
                raise forms.ValidationError(
                    "CNP-ul nu corespunde cu data nasterii."
                )

        # LABORATORUL 5 - TASK 3, CERINTA 3.e: validare compatibilitate departament
        departament = cleaned_data.get("departament")

        if tip_mesaj and departament:
            if departament not in tip_mesaj.departamente.all():
                raise forms.ValidationError(
                    "Departamentul selectat nu corespunde tipului de mesaj."
                )

        return cleaned_data

# LABORATORUL 5 - TASK 4, CERINTA 7: validare initiala
def valideaza_initiala_mare(text):
    if not text[0].isupper():
        raise forms.ValidationError(
            "Textul trebuie sa inceapa cu litera mare."
        )


# LABORATORUL 5 - TASK 4, CERINTA 7: validare culoare
def valideaza_culoare(text):
    for caracter in text:
        if not caracter.isalpha() and caracter not in " -":
            raise forms.ValidationError(
                "Culoarea poate contine doar litere, spatii si cratime."
            )

# LABORATORUL 5 - TASK 4, CERINTA 1: formular adaugare produs
class AdaugareProdusForm(forms.ModelForm):

    # LABORATORUL 5 - TASK 4, CERINTA 7: validatoare externe
    nume = forms.CharField(
        max_length=150,
        validators=[valideaza_initiala_mare],
        # LABORATORUL 5 - TASK 4, CERINTA 8: mesaje personalizate
        error_messages={
            "required": "Numele produsului este obligatoriu.",
            "max_length": "Numele produsului poate avea maximum 150 de caractere.",
            "null_characters_not_allowed": "Numele produsului nu poate contine caractere nule."
        }
    )

    culoare = forms.CharField(
        max_length=50,
        validators=[valideaza_initiala_mare, valideaza_culoare],
        # LABORATORUL 5 - TASK 4, CERINTA 8: mesaje personalizate
        error_messages={
            "required": "Culoarea produsului este obligatorie.",
            "max_length": "Culoarea poate avea maximum 50 de caractere.",
            "null_characters_not_allowed": "Culoarea nu poate contine caractere nule."
        }
    )

    # LABORATORUL 5 - TASK 4, CERINTA 3: campuri aditionale
    pret_achizitie = forms.DecimalField(
        max_digits=8,
        decimal_places=2,
        # LABORATORUL 5 - TASK 4, CERINTA 9: text explicativ
        help_text="Introduceti pretul de achizitie de la furnizor, in lei.",
        # LABORATORUL 5 - TASK 4, CERINTA 8: mesaje personalizate
        error_messages={
            "required": "Pretul de achizitie este obligatoriu.",
            "invalid": "Introduceti un pret de achizitie valid.",
            "max_digits": "Pretul de achizitie poate avea maximum 8 cifre.",
            "max_decimal_places": "Pretul de achizitie poate avea maximum 2 zecimale.",
            "max_whole_digits": "Pretul de achizitie poate avea maximum 6 cifre inainte de virgula."
        }
    )

    adaos_comercial = forms.DecimalField(
        max_digits=8,
        decimal_places=2,
        # LABORATORUL 5 - TASK 4, CERINTA 9: text explicativ
        help_text="Introduceti suma adaugata la pretul de achizitie, in lei.",
        # LABORATORUL 5 - TASK 4, CERINTA 8: mesaje personalizate
        error_messages={
            "required": "Adaosul comercial este obligatoriu.",
            "invalid": "Introduceti un adaos comercial valid.",
            "max_digits": "Adaosul comercial poate avea maximum 8 cifre.",
            "max_decimal_places": "Adaosul comercial poate avea maximum 2 zecimale.",
            "max_whole_digits": "Adaosul comercial poate avea maximum 6 cifre inainte de virgula."
        }
    )

    # LABORATORUL 5 - TASK 4, CERINTA 1, 2: configurare model
    class Meta:
        model = Produs
        fields = [
            "nume",
            "culoare",
            "categorie",
            "brand",
            "pret_achizitie",
            "adaos_comercial"
        ]
        # LABORATORUL 5 - TASK 4, CERINTA 4: etichete personalizate
        labels = {
            "categorie": "Categoria produsului",
            "brand": "Brandul produsului"
        }

        # LABORATORUL 5 - TASK 4, CERINTA 8: mesaje personalizate
        error_messages = {
            "categorie": {
                "required": "Selectati categoria produsului.",
                "invalid_choice": "Categoria selectata nu este valida.",
            },
            "brand": {
                "required": "Selectati brandul produsului.",
                "invalid_choice": "Brandul selectat nu este valid.",
            }
        }

    # LABORATORUL 5 - TASK 4, CERINTA 5: validare nume
    def clean_nume(self):
        nume = self.cleaned_data.get("nume")

        if len(nume) < 3:
            raise forms.ValidationError(
                "Numele produsului trebuie sa contina minimum 3 caractere."
            )

        return nume

    # LABORATORUL 5 - TASK 4, CERINTA 5: validare pret achizitie
    def clean_pret_achizitie(self):
        pret_achizitie = self.cleaned_data.get("pret_achizitie")

        if pret_achizitie <= 0:
            raise forms.ValidationError(
                "Pretul de achizitie trebuie sa fie pozitiv."
            )

        return pret_achizitie

    # LABORATORUL 5 - TASK 4, CERINTA 5: validare adaos comercial
    def clean_adaos_comercial(self):
        adaos_comercial = self.cleaned_data.get("adaos_comercial")

        if adaos_comercial < 0:
            raise forms.ValidationError(
                "Adaosul comercial nu poate fi negativ."
            )

        return adaos_comercial

    # LABORATORUL 5 - TASK 4, CERINTA 6: validare pret final
    def clean(self):
        cleaned_data = super().clean()

        pret_achizitie = cleaned_data.get("pret_achizitie")
        adaos_comercial = cleaned_data.get("adaos_comercial")

        if pret_achizitie is not None and adaos_comercial is not None:
            if pret_achizitie + adaos_comercial >= 1000000:
                raise forms.ValidationError(
                    "Pretul final al produsului nu poate depasi 999999.99 lei."
                )

        return cleaned_data

# LABORATORUL 6 - TASK 2 - CERINTA 3: formular inregistrare
class InregistrareForm(UserCreationForm):

    # LABORATOR 7 - TASK 1 - CERINTA 1: email obligatoriu
    email = forms.EmailField(
        required=True,
        label="Email"
    )

    # LABORATORUL 6 - TASK 2 - CERINTA 3: campuri profil optionale
    telefon = forms.CharField(
        required=False,
        max_length=20,
        label="Telefon"
    )

    strada = forms.CharField(
        required=False,
        max_length=150,
        label="Strada"
    )

    # LABORATORUL 6 - TASK 2 - CERINTA 3: configurare model
    class Meta:
        model = Utilizator
        fields = (
            "username",
            "first_name",
            "last_name",
            "email",
            "tara",
            "judet",
            "localitate"
        )

    # LABORATORUL 6 - TASK 2 - CERINTA 3: validare tara
    def clean_tara(self):
        tara = self.cleaned_data.get("tara")

        if len(tara) < 2:
            raise forms.ValidationError(
                "Tara trebuie sa contina minimum 2 caractere."
            )

        return tara

    # LABORATORUL 6 - TASK 2 - CERINTA 3: validare judet
    def clean_judet(self):
        judet = self.cleaned_data.get("judet")

        if len(judet) < 2:
            raise forms.ValidationError(
                "Judetul trebuie sa contina minimum 2 caractere."
            )

        return judet

    # LABORATORUL 6 - TASK 2 - CERINTA 3: validare localitate
    def clean_localitate(self):
        localitate = self.cleaned_data.get("localitate")

        if len(localitate) < 2:
            raise forms.ValidationError(
                "Localitatea trebuie sa contina minimum 2 caractere."
            )

        return localitate

    # LABORATORUL 6 - TASK 2 - CERINTA 3: salvare profil
    def save(self, commit=True):
        utilizator = super().save(commit=False)

        if commit:
            utilizator.save()

            telefon = self.cleaned_data.get("telefon")
            strada = self.cleaned_data.get("strada")

            if telefon or strada:
                Profil.objects.create(
                    utilizator=utilizator,
                    telefon=telefon or None,
                    strada=strada or None
                )

        return utilizator

# LABORATORUL 6 - TASK 2 - CERINTA 4: formular autentificare
class AutentificareForm(AuthenticationForm):

    # LABORATORUL 6 - TASK 2 - CERINTA 4: checkbox mentinere autentificare
    ramane_logat = forms.BooleanField(
        required=False,
        initial=False,
        label="Pastreaza-ma logat timp de o zi"
    )

# LABORATORUL 6 - TASK 2 - CERINTA 5: formular modificare date personale
class ModificareDateForm(forms.ModelForm):

    # LABORATORUL 6 - TASK 2 - CERINTA 5: campuri profil optionale
    telefon = forms.CharField(
        required=False,
        max_length=20,
        label="Telefon"
    )

    strada = forms.CharField(
        required=False,
        max_length=150,
        label="Strada"
    )

    # LABORATORUL 6 - TASK 2 - CERINTA 5: configurare model
    class Meta:
        model = Utilizator
        fields = (
            "username",
            "first_name",
            "last_name",
            "email",
            "tara",
            "judet",
            "localitate"
        )

    # LABORATORUL 6 - TASK 2 - CERINTA 5: preluare date profil
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        if self.instance and self.instance.pk:
            try:
                profil_utilizator = self.instance.profil
                self.fields["telefon"].initial = profil_utilizator.telefon
                self.fields["strada"].initial = profil_utilizator.strada

            except Profil.DoesNotExist:
                pass

    # LABORATORUL 6 - TASK 2 - CERINTA 5: salvare date profil
    def save(self, commit=True):
        utilizator = super().save(commit=commit)

        if commit:
            telefon = self.cleaned_data.get("telefon")
            strada = self.cleaned_data.get("strada")

            try:
                profil_utilizator = utilizator.profil

            except Profil.DoesNotExist:
                if telefon or strada:
                    Profil.objects.create(
                        utilizator=utilizator,
                        telefon=telefon or None,
                        strada=strada or None
                    )

            else:
                profil_utilizator.telefon = telefon or None
                profil_utilizator.strada = strada or None
                profil_utilizator.save()

        return utilizator


# LABORATOR 7 - TASK 2 - CERINTA 7: formular promotie
class PromotieForm(forms.Form):

    subiect = forms.CharField(
        label="Subiect",
        max_length=200
    )

    mesaj = forms.CharField(
        label="Mesaj",
        widget=forms.Textarea(attrs={
            "rows": 5
        })
    )

    nume = forms.CharField(
        label="Nume promotie",
        max_length=100
    )

    timp_promotie = forms.IntegerField(
        label="Timp promotie (zile)",
        min_value=1
    )

    categorii = forms.ModelMultipleChoiceField(
        label="Categorii",
        queryset=Categorie.objects.filter(
            nume__in=["Fitness", "Outdoor"]
        ),
        initial=lambda: Categorie.objects.filter(
            nume__in=["Fitness", "Outdoor"]
        ),
        widget=forms.SelectMultiple(attrs={
            "size": 2
        })
    )

# LABORATORUL 8, TASK 4, CERINTA 3 - formular moderator
class UtilizatorModeratorForm(forms.ModelForm):

    class Meta:
        model = Utilizator
        fields = (
            "first_name",
            "last_name",
            "email",
            "blocat"
        )
