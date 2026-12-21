from django.contrib import admin
# LABORATORUL 4 - TASK ADMIN, CERINTA 2: Formatare HTML personalizata
from django.utils.html import format_html
# LABORATORUL 4 - TASK ADMIN, CERINTA 10: Export JSON
from django.core import serializers
from django.http import HttpResponse
# LABORATORUL 8, TASK 2, CERINTA 1 - administrare utilizator, formular creare utilizator
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth.forms import UserCreationForm
# LABORATORUL 8, TASK 4, CERINTA 4 - import data curenta
from django.utils import timezone
# LABORATORUL 8, TASK 4, CERINTA 5 - import trimitere email, import setari email
from django.core.mail import send_mail
from django.conf import settings
# LABORATORUL 8, TASK 4, CERINTA 3 - import formular moderator
from .forms import UtilizatorModeratorForm
# LABORATORUL 8, TASK 4 - import grup
from django.contrib.auth.models import Group
# LABORATORUL 8, TASK 2, CERINTA 1 - model utilizator
from .models import Utilizator

# LABORATORUL 8, TASK 4 - traducere denumiri admin
Group._meta.verbose_name = "grup"
Group._meta.verbose_name_plural = "Grupuri"

Utilizator._meta.verbose_name = "utilizator"
Utilizator._meta.verbose_name_plural = "Utilizatori"

# LABORATORUL 3 - TASK 2
from .models import (
    Brand,
    Categorie,
    Colectie,
    InstructiuneIntretinere,
    Material,
    Produs
)


# LABORATORUL 4 - TASK ADMIN, CERINTA 8: Personalizare interfata admin
admin.site.site_title = "KomfortSchuhe Admin"
admin.site.site_header = "KomfortSchuhe - Panou de administrare"
admin.site.index_title = "Administrarea magazinului online KomfortSchuhe"
# admin.site.site_url = "/magazin/"
# LABORATORUL 12 - ASPECT: pagina principala
admin.site.site_url = "/aplicatie/"

@admin.register(Categorie)
class CategorieAdmin(admin.ModelAdmin):
    list_display = ('nume', 'ordine_afisare', 'culoare')
    # LABORATORUL 4 - TASK ADMIN, CERINTA 3: Cautare categorii
    search_fields = (
        'nume',
        'descriere'
    )
    search_help_text = "Cautati dupa nume sau descriere."

@admin.register(Brand)
class BrandAdmin(admin.ModelAdmin):
    list_display = ('nume', 'tara_origine', 'an_infiintare')
    # LABORATORUL 4 - TASK ADMIN, CERINTA 3: Cautare branduri
    search_fields = (
        'nume',
        'tara_origine'
    )
    search_help_text = "Cautati dupa nume sau tara de origine."

    # LABORATORUL 4 - TASK ADMIN, CERINTA 7: Sectiuni formular brand
    fieldsets = (
        ('Informatii generale', {
            'fields': ('nume',)
        }),
        ('Informatii suplimentare', {
            'fields': ('tara_origine', 'an_infiintare'),
            'classes': ('collapse',)
        }),
    )

@admin.register(Material)
class MaterialAdmin(admin.ModelAdmin):
    list_display = ('nume', 'tip_material')
    # LABORATORUL 4 - TASK ADMIN, CERINTA 3: Cautare materiale
    search_fields = (
        'nume',
        'descriere'
    )
    search_help_text = "Cautati materialele dupa nume sau descriere."

@admin.register(Colectie)
class ColectieAdmin(admin.ModelAdmin):
    list_display = ('nume', 'sezon', 'an_lansare')
    # LABORATORUL 4 - TASK ADMIN, CERINTA 3: Cautare colectii
    search_fields = (
        'nume',
        'sezon'
    )
    search_help_text = "Cautati colectiile dupa nume sau sezon."

@admin.register(Produs)
class ProdusAdmin(admin.ModelAdmin):
    # LABORATORUL 4 - TASK ADMIN, CERINTA 1: Coloane produse
    list_display = (
        'nume',
        'stoc',
        'pret_formatat', # inlocuit pret cu pret_formatat
        'brand',
        'brand__tara_origine', # notatia __
        'categorie',
        'colectie',
        'marimi_disponibile',
        'tip_inchidere',
        'impermeabil'
    )
    # LABORATORUL 4 - TASK ADMIN, CERINTA 2: Metoda pret formatat
    @admin.display(description="Pret")
    def pret_formatat(self, obj):
        return format_html(
            '<strong style="color: red;">{} lei</strong>',
            obj.pret
        )
    # LABORATORUL 4 - TASK ADMIN, CERINTA 3: Cautare produse
    search_fields = (
        'nume',
        'descriere'
    )
    search_help_text = "Cautati produsele dupa nume sau descriere."

    # LABORATORUL 4 - TASK ADMIN, CERINTA 4: Sortare produse
    ordering = ('-pret',)

    # LABORATORUL 4 - TASK ADMIN, CERINTA 5: Filtre laterale produse
    list_filter = (
        'brand',
        'categorie',
        'colectie',
        'impermeabil',
        'tip_inchidere'
    )
    # LABORATORUL 4 - TASK ADMIN, CERINTA 6: Paginare produse
    list_per_page = 5

    # LABORATORUL 4 - TASK ADMIN, CERINTA 10: Actiuni personalizate
    actions = (
    'marcheaza_stoc_epuizat',
    'exporta_json'
    )

    # Actiunea 1: Setarea stocului la zero
    @admin.action(description="Marcheaza produsele ca epuizate")
    def marcheaza_stoc_epuizat(self, request, queryset):
        queryset.update(stoc=0)

    # Actiunea 2: Exportarea produselor selectate in JSON
    @admin.action(description="Exporta produsele selectate in JSON")
    def exporta_json(self, request, queryset):
        response = HttpResponse(content_type="application/json")
        response["Content-Disposition"] = 'attachment; filename="produse.json"'
        serializers.serialize("json", queryset, stream=response, indent=4)
        return response

@admin.register(InstructiuneIntretinere)
class InstructiuneIntretinereAdmin(admin.ModelAdmin):
    list_display = (
        'produs',
        'numar_instructiune',
        'tip_intretinere',
        'este_avertisment'
    )
    # LABORATORUL 4 - TASK ADMIN, CERINTA 3: Cautare instructiuni
    search_fields = (
        'descriere',
        'tip_intretinere'
    )
    search_help_text = "Cautati instructiunile dupa descriere sau tipul de intretinere."

# LABORATORUL 8, TASK 2, CERINTA 1 - formular creare
class UtilizatorCreationForm(UserCreationForm):

    class Meta(UserCreationForm.Meta):
        model = Utilizator
        fields = ("username",)


# # LABORATORUL 8, TASK 2, CERINTA 1 - administrare utilizator
# @admin.register(Utilizator)
# class UtilizatorAdmin(UserAdmin):

#     add_form = UtilizatorCreationForm

#     # LABORATORUL 8, TASK 2, CERINTA 1 - campuri suplimentare
#     add_fieldsets = (
#         (None, {
#             "classes": ("wide",),
#             "fields": ("username", "password1", "password2"),
#         }),
#     )

#     fieldsets = UserAdmin.fieldsets + (
#         ("Date suplimentare", {
#             "fields": ("tara", "judet", "localitate"),
#         }),
#     )


# LABORATORUL 8, TASK 2, CERINTA 1 - administrare utilizator
@admin.register(Utilizator)
class UtilizatorAdmin(UserAdmin):

    add_form = UtilizatorCreationForm

    # LABORATORUL 8, TASK 4, CERINTA 6 - afisare stare blocare
    list_display = UserAdmin.list_display + ("blocat",)

    # LABORATORUL 8, TASK 4, CERINTA 6 - incarcare stiluri
    class Media:
        css = {
            "all": ("website_magazin/css/admin.css",)
        }

    # LABORATORUL 8, TASK 2, CERINTA 1 - campuri suplimentare
    add_fieldsets = (
        (None, {
            "classes": ("wide",),
            "fields": ("username", "password1", "password2"),
        }),
    )

    fieldsets = UserAdmin.fieldsets + (
        ("Date suplimentare", {
            "fields": ("tara", "judet", "localitate", "blocat", "data_blocarii"),
        }),
    )

    # LABORATORUL 8, TASK 4, CERINTA 3 - formular moderator
    def get_form(self, request, obj=None, **kwargs):

        if request.user.groups.filter(name="Moderatori").exists():
            kwargs["form"] = UtilizatorModeratorForm

        return super().get_form(request, obj, **kwargs)

    # LABORATORUL 8, TASK 4, CERINTA 3 - limitare campuri
    def get_fieldsets(self, request, obj=None):

        if obj and request.user.groups.filter(name="Moderatori").exists():
            return (
                ("Informatii utilizator", {
                    "fields": ("first_name", "last_name", "email", "blocat", "data_blocarii"),
                }),
            )

        return super().get_fieldsets(request, obj)

    # LABORATORUL 8, TASK 4, CERINTA 3 - data needitabila
    def get_readonly_fields(self, request, obj=None):

        readonly_fields = list(super().get_readonly_fields(request, obj))

        if "data_blocarii" not in readonly_fields:
            readonly_fields.append("data_blocarii")

        return readonly_fields


    # LABORATORUL 8, TASK 4, CERINTA 4 - data blocarii
    def save_model(self, request, obj, form, change):

        blocat_anterior = False

        if change:
            utilizator_anterior = Utilizator.objects.get(pk=obj.pk)
            blocat_anterior = utilizator_anterior.blocat

        if obj.blocat:
            if not change or not blocat_anterior or not obj.data_blocarii:
                obj.data_blocarii = timezone.now()
        else:
            obj.data_blocarii = None

        super().save_model(request, obj, form, change)

        # LABORATORUL 8, TASK 4, CERINTA 5 - notificare email
        if change and blocat_anterior != obj.blocat and obj.email:

            if obj.blocat:
                subiect = "Cont blocat - KomfortSchuhe"
                mesaj = (
                    f"Buna ziua, {obj.first_name}!\n\n"
                    "Contul tau KomfortSchuhe a fost blocat."
                )
            else:
                subiect = "Cont deblocat - KomfortSchuhe"
                mesaj = (
                    f"Buna ziua, {obj.first_name}!\n\n"
                    "Contul tau KomfortSchuhe a fost deblocat."
                )

            send_mail(
                subiect,
                mesaj,
                settings.DEFAULT_FROM_EMAIL,
                [obj.email]
            )
