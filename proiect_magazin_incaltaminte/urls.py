"""
URL configuration for proiect_magazin_incaltaminte project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include

# LABORATORUL 4 - TASK QUERYSETS, CERINTA 1: Importuri pentru fisierele media
from django.conf import settings
from django.conf.urls.static import static


# LABORATORUL 9 - TASK 2, CERINTA 1 - import generic sitemap, view sitemap, modele publice, clasa statica
from django.contrib.sitemaps import GenericSitemap
from django.contrib.sitemaps.views import sitemap
from website_magazin.models import Produs, Categorie
from website_magazin.sitemaps import VederiStaticeSitemap

# LABORATORUL 11 - TASK 8
from django.conf.urls.i18n import i18n_patterns
from website_magazin import views


# LABORATORUL 9 - TASK 2, CERINTA 1 - informatii produse
info_produse = {
    'queryset': Produs.objects.all().order_by('id_produs'),
}

# LABORATORUL 9 - TASK 2, CERINTA 1 - sitemap produse
sitemap_produse = GenericSitemap(
    info_produse,
    priority=0.7,
    changefreq='monthly'
)

# LABORATORUL 9 - TASK 2, CERINTA 1 - informatii categorii
info_categorii = {
    'queryset': Categorie.objects.all(),
}

# LABORATORUL 9 - TASK 2, CERINTA 1 - sitemap categorii
sitemap_categorii = GenericSitemap(
    info_categorii,
    priority=0.6,
    changefreq='monthly'
)

# LABORATORUL 9 - TASK 2, CERINTA 1 - toate sitemapurile
sitemaps = {
    'produse': sitemap_produse,
    'categorii': sitemap_categorii,
    'static': VederiStaticeSitemap,
}


# LABORATORUL 1 - CERINTA 2: Rutele proiectului
urlpatterns = [
    path('admin/', admin.site.urls),
    # path('', include('website_magazin.urls')),
    # LABORATOR 7 - TASK 1 - CERINTA 5 - prefix aplicatie
    path('aplicatie/', include('website_magazin.urls')),
        # LABORATORUL 9 - TASK 2, CERINTA 1 - ruta sitemap xml
    path(
        'sitemap.xml',
        sitemap,
        {'sitemaps': sitemaps},
        name='django.contrib.sitemaps.views.sitemap'
    ),
]

# LABORATORUL 11 - TASK 8: ruta multilingva
urlpatterns += i18n_patterns(
    path("aplicatie/despre", views.despre, name="despre"),
    prefix_default_language=False
)

# LABORATORUL 4 - TASK QUERYSETS, CERINTA 1: Servirea fisierelor media
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
