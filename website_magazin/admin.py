from django.contrib import admin
# LABORATORUL 4 - TASK ADMIN, CERINTA 2: Formatare HTML personalizata
from django.utils.html import format_html
# LABORATORUL 4 - TASK ADMIN, CERINTA 10: Export JSON
from django.core import serializers
from django.http import HttpResponse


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
admin.site.site_url = "/magazin/"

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
