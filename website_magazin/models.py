from django.db import models
from django.contrib.postgres.fields import ArrayField
from django.utils import timezone
from django.core.validators import MinValueValidator, MaxValueValidator
# LABORATORUL 4 - TASK QUERYSETS, CERINTA 2: Generarea URL produselor
from django.urls import reverse
# LABORATORUL 6 - TASK 2 - CERINTA 2: importuri utilizator
from django.conf import settings
from django.contrib.auth.models import AbstractUser
# LABORATORUL 9 - TASK 4 - import parsare url
from urllib.parse import urlparse
# LABORATORUL 12 - ASPECT: import parse_qsl
from urllib.parse import parse_qsl


# LABORATORUL 6 - TASK 2 - CERINTA 2 - model utilizator
class Utilizator(AbstractUser):
    REQUIRED_FIELDS = ["email", "tara", "judet", "localitate"]
    tara = models.CharField(max_length=60)
    judet = models.CharField(max_length=60)
    localitate = models.CharField(max_length=100)

    # LABORATOR 7 - TASK 1 - CERINTA 1 - campuri confirmare
    cod = models.CharField(max_length=100, null=True)
    email_confirmat = models.BooleanField(default=False, null=False)
    # LABORATOR 7 - TASK 1 - CERINTA 10 - data generare cod
    cod_generat_la = models.DateTimeField(null=True, blank=True)

    # LABORATOR 7 - TASK 3 - CERINTA 1.4: data deblocare
    blocat_pana_la = models.DateTimeField(null=True, blank=True)
    # LABORATOR 7 - TASK 3 - CERINTA 1.7: token deblocare
    cod_deblocare = models.CharField(max_length=100, null=True, blank=True)


    # LABORATORUL 8, TASK 4, CERINTA 1 - campuri blocare
    blocat = models.BooleanField(default=False)
    data_blocarii = models.DateTimeField(null=True, blank=True)

    # LABORATORUL 9 - TASK 5 - CERINTELE 7-10: notificare profil incomplet
    notificare_profil = models.BooleanField(default=False)
    ultima_notificare_profil = models.DateTimeField(null=True, blank=True)


# LABORATORUL 6 - TASK 2 - CERINTA 2 - model profil
class Profil(models.Model):

    id_profil = models.AutoField(primary_key=True)
    utilizator = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="profil",
        db_column="utilizator_id"
    )
    telefon = models.CharField(
        max_length=20,
        blank=True,
        null=True
    )
    strada = models.CharField(
        max_length=150,
        blank=True,
        null=True
    )

# LAB 3 - TASK 1
# MODEL 1: CATEGORIE

class Categorie(models.Model):

    id_categorie = models.AutoField(primary_key=True)

    # Cerintele 2, 9
    nume = models.CharField(
        max_length=60,
        unique=True,
        error_messages={
            "unique": "Exista deja o categorie cu acest nume.",
            "max_length": "Numarul maxim de caractere este 60."
        }
    )

    # Cerinta 1
    descriere = models.TextField(
        blank=True,
        null=True
    )

    # Cerintele 6, 7
    culoare = models.CharField(
        max_length=7,
        default="#1E40AF",
        help_text="Introduceti culoarea in format HEX, de exemplu #FF5733."
    )

    # Cerintele 1, 3, 7
    sigla = models.SlugField(
        max_length=80,
        blank=True,
        null=True,
        help_text="Numele iconitei, de exemplu fa-shoe-prints."
    )

    # Cerintele 6, 7, 9, 11
    ordine_afisare = models.PositiveIntegerField(
        default=1,
        db_index=True,
        help_text="Pozitia categoriei in meniu, incepand de la 1.",
        error_messages={
            "invalid": "Introduceti un numar intreg valid."
        }
    )

    class Meta:
        verbose_name = 'categorie'
        verbose_name_plural = 'categorii'
        # Cerinta 4
        ordering = ["ordine_afisare", "nume"]

        # Cerinta 10
        constraints = [
            models.CheckConstraint(
                condition=models.Q(ordine_afisare__gte=1),
                name="categorie_ordine_minim_1"
            )
        ]

    def __str__(self):
        return self.nume

    # LABORATORUL 9 - TASK 2, CERINTA 1 - url categorie
    def get_absolute_url(self):
        return reverse("categorii", kwargs={"nume_categorie": self.nume})



# LAB 3 - TASK 1 - PROGRES DUPA CATEGORIE (1/6 modele)
# 1. 2/5 campuri cu NULL
# 2. 1/1 camp unic
# 3. 1/1 SlugField
# 4. 1/2 modele cu ordering
# 5. 0/1 campuri cu choices
# 6. 2/4 campuri cu default
# 6. 0/1 campuri cu default + blank=True
# 7. 3/5 campuri cu help_text
# 8. 0/1 campuri DateTimeField cu default
# 9. 2/5 campuri cu error_messages
# 10. 1/5 constrangeri models.Q
# 11. 1/4 campuri indexate
# 12. 0/1 ImageField sau FileField


# MODEL 2: BRAND
class Brand(models.Model):

    id_brand = models.AutoField(primary_key=True)

    # Cerintele 2, 9
    nume = models.CharField(
        max_length=80,
        unique=True,
        error_messages={
            "unique": "Acest brand exista deja."
        }
    )

    # Cerintele 1, 7, 9, 11
    tara_origine = models.CharField(
        max_length=60,
        blank=True,
        null=True,
        db_index=True,
        help_text="Tara in care a fost fondat brandul.",
        error_messages={
            "max_length": "Tara nu poate depasi 60 de caractere."
        }
    )

    # Cerintele 1, 7, 9
    an_infiintare = models.PositiveIntegerField(
        blank=True,
        null=True,
        help_text="Anul in care a fost fondat brandul.",
        error_messages={
            "invalid": "Introduceti un an valid."
        }
    )

    class Meta:
        verbose_name = 'brand'
        verbose_name_plural = 'branduri'
        # Cerinta 4
        ordering = ["nume"]

        # Cerinta 10
        constraints = [
            models.CheckConstraint(
                condition=(
                    models.Q(an_infiintare__gte=1800) |
                    models.Q(an_infiintare__isnull=True)
                ),
                name="brand_an_minim_1800"
            )
        ]

    def __str__(self):
        return self.nume


# LAB 3 - TASK 1 - PROGRES DUPA BRAND (2/6 modele)
# 1. 4/5 campuri cu NULL
# 2. 1/1 camp unic
# 3. 1/1 SlugField
# 4. 2/2 modele cu ordering
# 5. 0/1 campuri cu choices
# 6. 2/4 campuri cu default
# 6. 0/1 campuri cu default + blank=True
# 7. 5/5 campuri cu help_text
# 8. 0/1 campuri DateTimeField cu default
# 9. 5/5 campuri cu error_messages
# 10. 2/5 constrangeri models.Q
# 11. 2/4 campuri indexate
# 12. 0/1 ImageField sau FileField


# MODEL 3: MATERIAL
class Material(models.Model):

    id_material = models.AutoField(primary_key=True)

    # Cerinta 5
    TIPURI_MATERIAL = [
        ("textil", "Textil"),
        ("piele", "Piele"),
        ("cauciuc", "Cauciuc"),
        ("spuma", "Spuma"),
        ("sintetic", "Sintetic")
    ]

    # Cerinta 2
    nume = models.CharField(
        max_length=80,
        unique=True
    )

    # Cerintele 1, 6
    descriere = models.TextField(
        blank=True,
        null=True,
        default="Fara descriere"
    )

    # Cerintele 5, 6, 11
    tip_material = models.CharField(
        max_length=20,
        choices=TIPURI_MATERIAL,
        default="textil",
        db_index=True
    )

    class Meta:
        verbose_name = 'material'
        verbose_name_plural = 'materiale'
        # Cerinta 10
        constraints = [
            models.CheckConstraint(
                condition=models.Q(
                    tip_material__in=[
                        "textil",
                        "piele",
                        "cauciuc",
                        "spuma",
                        "sintetic"
                    ]
                ),
                name="material_tip_permis"
            )
        ]

    def __str__(self):
        return self.nume


# LAB 3 - TASK 1 - PROGRES DUPA MATERIAL (3/6 modele)
# 1. 5/5 campuri cu NULL
# 2. 1/1 camp unic
# 3. 1/1 SlugField
# 4. 2/2 modele cu ordering
# 5. 1/1 campuri cu choices
# 6. 4/4 campuri cu default
# 6. 1/1 campuri cu default + blank=True
# 7. 5/5 campuri cu help_text
# 8. 0/1 campuri DateTimeField cu default
# 9. 5/5 campuri cu error_messages
# 10. 3/5 constrangeri models.Q
# 11. 3/4 campuri indexate
# 12. 0/1 ImageField sau FileField


# MODEL 4: COLECTIE
class Colectie(models.Model):

    id_colectie = models.AutoField(primary_key=True)

    # Cerinta 5
    SEZOANE = [
        ("primavara", "Primavara"),
        ("vara", "Vara"),
        ("toamna", "Toamna"),
        ("iarna", "Iarna")
    ]

    nume = models.CharField(
        max_length=100
    )

    # Cerintele 5, 11
    sezon = models.CharField(
        max_length=20,
        choices=SEZOANE,
        db_index=True
    )

    # Cerinta 7
    an_lansare = models.PositiveIntegerField(
        help_text="Anul lansarii colectiei, de exemplu 2026."
    )

    class Meta:
        verbose_name = 'colectie'
        verbose_name_plural = 'colectii'
        # Cerinta 10
        constraints = [
            models.CheckConstraint(
                condition=models.Q(an_lansare__gte=1900),
                name="colectie_an_minim_1900"
            )
        ]

    def __str__(self):
        return self.nume


# LAB 3 - TASK 1 - PROGRES DUPA COLECTIE (4/6 modele)
# 1. 5/5 campuri cu NULL
# 2. 1/1 camp unic
# 3. 1/1 SlugField
# 4. 2/2 modele cu ordering
# 5. 1/1 campuri cu choices
# 6. 4/4 campuri cu default
# 6. 1/1 campuri cu default + blank=True
# 7. 5/5 campuri cu help_text
# 8. 0/1 campuri DateTimeField cu default
# 9. 5/5 campuri cu error_messages
# 10. 4/5 constrangeri models.Q
# 11. 4/4 campuri indexate
# 12. 0/1 ImageField sau FileField


# MODEL 5: PRODUS
class Produs(models.Model):

    id_produs = models.AutoField(primary_key=True)

    TIPURI_INCHIDERE = [
        ("sireturi", "Sireturi"),
        ("slip_on", "Slip-on"),
        ("velcro", "Velcro")
    ]

    # Cerinta 9
    nume = models.CharField(
        max_length=150,
        error_messages={
            "max_length": "Numele produsului este prea lung."
        }
    )

    # Cerinta 1
    descriere = models.TextField(
        blank=True,
        null=True
    )

    # Cerintele 10, 11
    pret = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        db_index=True
    )

    marimi_disponibile = ArrayField(
        models.PositiveIntegerField(),
        default=list,
        blank=True
    )

    # LABORATORUL 4 - TASK QUERYSETS, CERINTA 4: Tagurile produsului
    taguri = ArrayField(
        models.CharField(max_length=50, blank=True),
        default=list,
        blank=True
    )

    culoare = models.CharField(
        max_length=50
    )

    # Cerinta 5
    tip_inchidere = models.CharField(
        max_length=20,
        choices=TIPURI_INCHIDERE,
        default="sireturi"
    )

    impermeabil = models.BooleanField(
        default=False
    )

    # Cerinta 1
    data_lansare = models.DateField(
        blank=True,
        null=True
    )

    stoc = models.PositiveIntegerField(
        default=0
    )

    # Cerintele 1, 12
    imagine = models.ImageField(
        upload_to="produse/",
        blank=True,
        null=True
    )

    # Cerinta 8
    data_adaugare = models.DateTimeField(
        default=timezone.now
    )

    # Relatii One-to-Many
    categorie = models.ForeignKey(
        Categorie,
        on_delete=models.PROTECT,
        related_name="produse",
        db_column="id_categorie"
    )

    brand = models.ForeignKey(
        Brand,
        on_delete=models.PROTECT,
        related_name="produse",
        db_column="id_brand"
    )

    colectie = models.ForeignKey(
        Colectie,
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
        related_name="produse",
        db_column="id_colectie"
    )

    # Relatie Many-to-Many
    materiale = models.ManyToManyField(
        Material,
        blank=True,
        related_name="produse"
    )

    class Meta:
        verbose_name = 'produs'
        verbose_name_plural = 'produse'
        # Cerinta 10
        constraints = [
            models.CheckConstraint(
                condition=models.Q(pret__gt=0),
                name="produs_pret_pozitiv"
            )
        ]

    def __str__(self):
        return self.nume

    # LABORATORUL 4 - TASK QUERYSETS, CERINTA 2: URL individual al produsului
    def get_absolute_url(self):
        return reverse("detalii_produs", kwargs={"id_produs": self.id_produs})

# LABORATOR 7 - TASK 2 - CERINTA 1: inregistrare vizualizari
class Vizualizare(models.Model):

    utilizator = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    produs = models.ForeignKey(
        Produs,
        on_delete=models.CASCADE
    )

    data_vizualizarii = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "vizualizari"

# LAB 3 - TASK 1 - PROGRES DUPA PRODUS (5/6 modele)
# 1. 5/5 campuri cu NULL
# 2. 1/1 camp unic
# 3. 1/1 SlugField
# 4. 2/2 modele cu ordering
# 5. 1/1 campuri cu choices
# 6. 4/4 campuri cu default
# 6. 1/1 campuri cu default + blank=True
# 7. 5/5 campuri cu help_text
# 8. 1/1 campuri DateTimeField cu default
# 9. 5/5 campuri cu error_messages
# 10. 5/5 constrangeri models.Q
# 11. 4/4 campuri indexate
# 12. 1/1 ImageField sau FileField


# MODEL 6: INSTRUCTIUNE INTRETINERE
class InstructiuneIntretinere(models.Model):

    # Cerinta 5
    TIPURI_INTRETINERE = [
        ("curatare", "Curatare"),
        ("uscare", "Uscare"),
        ("depozitare", "Depozitare")
    ]

    id_instructiune = models.AutoField(
        primary_key=True
    )

    # Relatie One-to-Many
    produs = models.ForeignKey(
        Produs,
        on_delete=models.CASCADE,
        related_name="instructiuni_intretinere",
        db_column="id_produs"
    )

    numar_instructiune = models.PositiveIntegerField()

    descriere = models.TextField()

    # Cerinta 5
    tip_intretinere = models.CharField(
        max_length=20,
        choices=TIPURI_INTRETINERE
    )

    este_avertisment = models.BooleanField(
        default=False
    )

    class Meta:
        verbose_name = 'instructiune de intretinere'
        verbose_name_plural = 'instructiuni de intretinere'
        # Cerinta 4
        ordering = ["produs_id", "numar_instructiune"]

        constraints = [
            models.UniqueConstraint(
                fields=["produs", "numar_instructiune"],
                name="instructiune_unica_per_produs"
            ),

            # Cerinta 10
            models.CheckConstraint(
                condition=models.Q(numar_instructiune__gte=1),
                name="instructiune_numar_minim_1"
            )
        ]

    def __str__(self):
        return f"{self.produs.nume} - Instructiunea {self.numar_instructiune}"


# LAB 3 - TASK 1 - PROGRES FINAL (6/6 modele)
# 1. 5/5 campuri cu NULL
# 2. 1/1 camp unic
# 3. 1/1 SlugField
# 4. 2/2 modele cu ordering
# 5. 1/1 campuri cu choices
# 6. 4/4 campuri cu default
# 6. 1/1 campuri cu default + blank=True
# 7. 5/5 campuri cu help_text
# 8. 1/1 campuri DateTimeField cu default
# 9. 5/5 campuri cu error_messages
# 10. 5/5 constrangeri models.Q
# 11. 4/4 campuri indexate
# 12. 1/1 ImageField sau FileField


# LABORATORUL 5 - TASK 3, CERINTA 1.G: model departament
class Departament(models.Model):

    id_departament = models.AutoField(primary_key=True)

    nume = models.CharField(
        max_length=50,
        unique=True
    )

    # LABORATORUL 6 - TASK 2 - CERINTA 2 - sef optional
    sef = models.ForeignKey(
        "Angajat",
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
        related_name="departamente_conduse",
        db_column="sef_id"
    )

    def __str__(self):
        return self.nume

# LABORATORUL 6 - TASK 2 - CERINTA 2 - model angajat
class Angajat(models.Model):

    id_angajat = models.AutoField(primary_key=True)

    utilizator = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="angajat",
        db_column="utilizator_id"
    )

    departament = models.ForeignKey(
        Departament,
        on_delete=models.PROTECT,
        related_name="angajati",
        db_column="departament_id"
    )

    functie = models.CharField(max_length=100)

    data_angajare = models.DateField()

# LABORATORUL 6 - TASK 2 - CERINTA 2 - model comanda
class Comanda(models.Model):

    id_comanda = models.AutoField(primary_key=True)
    utilizator = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="comenzi",
        db_column="utilizator_id"
    )
# LABORATORUL 6 - TASK 2 - CERINTA 2 - completare model comanda
    produse = models.ManyToManyField(
        "Produs",
        through="DetaliuComanda",
        related_name="comenzi"
    )

    data_inregistrare = models.DateTimeField(
        default=timezone.now
    )
    prin_curier = models.BooleanField()
    status = models.CharField(max_length=30)

# LABORATORUL 6 - TASK 2 - CERINTA 2 - model detaliu comanda
class DetaliuComanda(models.Model):

    id_detaliu = models.AutoField(primary_key=True)

    comanda = models.ForeignKey(
        Comanda,
        on_delete=models.CASCADE,
        related_name="detalii",
        db_column="comanda_id"
    )

    produs = models.ForeignKey(
        Produs,
        on_delete=models.CASCADE,
        related_name="detalii_comenzi",
        db_column="produs_id"
    )
    cantitate = models.IntegerField()

    # LABORATORUL 11 - TASK 2, CERINTA 1: programare feedback
    data_feedback = models.DateTimeField(null=True)

# LABORATORUL 6 - TASK 2 - CERINTA 2 - model review
class Review(models.Model):
    id_review = models.AutoField(primary_key=True)
    utilizator = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="reviewuri",
        db_column="utilizator_id"
    )
    produs = models.ForeignKey(
        Produs,
        on_delete=models.CASCADE,
        related_name="reviewuri",
        db_column="produs_id"
    )
    titlu = models.CharField(max_length=200)
    comentariu = models.TextField()

# LABORATORUL 6 - TASK 2 - CERINTA 2 - model voucher
class Voucher(models.Model):
    id_voucher = models.AutoField(primary_key=True)
    utilizator = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="vouchere",
        db_column="utilizator_id"
    )
    cod = models.CharField(max_length=50)
    procent_reducere = models.DecimalField(max_digits=5, decimal_places=2)
    data_expirare = models.DateField()

# LABORATORUL 6 - TASK 2 - CERINTA 2 - model produs favorit
class ProdusFavorit(models.Model):
    id_favorit = models.AutoField(primary_key=True)
    utilizator = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="produse_favorite",
        db_column="utilizator_id"
    )
    produs = models.ForeignKey(
        Produs,
        on_delete=models.CASCADE,
        related_name="utilizatori_favoriti",
        db_column="produs_id"
    )
    data_adaugare = models.DateTimeField(auto_now_add=True)

# LABORATORUL 5 - TASK 3, CERINTA 1.G: model tip mesaj
class TipMesaj(models.Model):

    id_tip_mesaj = models.AutoField(primary_key=True)

    nume = models.CharField(
        max_length=50,
        unique=True
    )

    minim_zile_asteptare = models.PositiveSmallIntegerField(
        default=0,
        validators=[MinValueValidator(0), MaxValueValidator(30)],
        help_text="Numarul minim de zile de asteptare pentru acest tip de mesaj."
    )

    # LABORATORUL 5 - TASK 3, CERINTA 1.G: relatie many-to-many
    departamente = models.ManyToManyField(
        Departament,
        related_name="tipuri_mesaje"
    )

    class Meta:
        constraints = [
            models.CheckConstraint(
                condition=models.Q(minim_zile_asteptare__lte=30),
                name="tip_mesaj_minim_zile_max_30"
            )
        ]

    def __str__(self):
        return self.nume

# LABORATOR 7 - TASK 2 - CERINTA 5: model promotie
class Promotie(models.Model):
    nume = models.CharField(max_length=100)
    data_creare = models.DateTimeField(auto_now_add=True)
    data_expirare = models.DateTimeField()
    subiect = models.CharField(max_length=200)
    mesaj = models.TextField()
    categorii = models.ManyToManyField(Categorie)

    class Meta:
        db_table = "promotii"


# LABORATOR 7 - TASK 3 - CERINTA 1.3: salvare incercari esuate
class IncercareAutentificare(models.Model):
    username = models.CharField(max_length=150)
    ip = models.GenericIPAddressField()
    data = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "incercari_autentificare"



# LABORATORUL 9 - TASK 4 - liste calendaristice
zile = ["Luni", "Marti", "Miercuri", "Joi", "Vineri", "Sambata", "Duminica"]
luni = ["Ianuarie", "Februarie", "Martie", "Aprilie", "Mai", "Iunie", "Iulie", "August", "Septembrie", "Octombrie", "Noiembrie", "Decembrie"]


# LABORATORUL 9 - TASK 4 - model accesare
class Accesare(models.Model):

    url = models.TextField()
    ip_client = models.GenericIPAddressField(null=True, blank=True)
    parametri = models.JSONField(default=dict, blank=True)
    data = models.DateTimeField(default=timezone.now)
    # LABORATORUL 11 - TASK 3: comenzi sql
    comenzi_sql = models.JSONField(null=True)

    # LABORATORUL 1 - CERINTA 5: Lista parametrilor
    def lista_parametri(self):
        # return list(self.parametri.items())
        # LABORATORUL 12 - ASPECT: lista parametrilor
        query = urlparse(self.url).query
        if query:
            parametri = parse_qsl(query, keep_blank_values=True)
            return [(nume, valoare or None) for nume, valoare in parametri]

        lista = []
        for nume, valori in self.parametri.items():
            if not isinstance(valori, list):
                valori = [valori]
            for valoare in valori:
                lista.append((nume, valoare or None))
        return lista

    # LABORATORUL 1 - CERINTA 6: URL complet
    def string_url(self):
        return self.url

    # LABORATORUL 1 - CERINTA 6: Pagina accesata
    def pagina(self):
        return urlparse(self.url).path

    # LABORATORUL 1 - CERINTA 10: Varianta noua
    # LABORATORUL 9 - TASK 4 - conversie timp local
    def calculeaza_data(self, format="%A, %d %B %Y", tip=""):

        data_locala = timezone.localtime(self.data)

        nume_zi = zile[data_locala.weekday()]
        zi = data_locala.day
        nume_luna = luni[data_locala.month - 1]

        if tip == "zi":
            format_data = "%d %B %Y"
        else:
            format_data = format

        format_data = format_data.replace("%A", nume_zi)
        format_data = format_data.replace("%B", nume_luna)
        format_data = format_data.replace("%d", str(zi))

        data_formatata = data_locala.strftime(format_data)
        ora_formatata = data_locala.strftime("%H:%M:%S")

        if tip == "zi":
            return f"<p>{data_formatata}</p>"
        elif tip == "timp":
            return f"<p>{ora_formatata}</p>"
        else:
            return f"<p>{data_formatata} - Ora: {ora_formatata}</p>"

    # LABORATORUL 1 - CERINTA 9: Afisarea datelor unei accesari
    def __str__(self):
        return f"id: {self.id}\nip_client: {self.ip_client}\nstring_url: {self.string_url()}\npagina: {self.pagina()}\ncalculeaza_data: {self.calculeaza_data()}\nlista_parametri: {self.lista_parametri()}"


# LABORATORUL 11 - TASK 2, CERINTA 5: model nota
class Nota(models.Model):

    utilizator = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    produs = models.ForeignKey(
        Produs,
        on_delete=models.CASCADE
    )

    nota = models.IntegerField()

    data = models.DateTimeField(auto_now_add=True)

    # LABORATORUL 11 - TASK 2, CERINTA 5: unicitate nota
    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["utilizator", "produs"],
                name="nota_unica_utilizator_produs"
            )
        ]
