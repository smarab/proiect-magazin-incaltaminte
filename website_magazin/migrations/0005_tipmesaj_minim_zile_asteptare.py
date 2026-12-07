from django.db import migrations, models
import django.core.validators


def populeaza_date_initiale(apps, schema_editor):
    Departament = apps.get_model("website_magazin", "Departament")
    TipMesaj = apps.get_model("website_magazin", "TipMesaj")
    db_alias = schema_editor.connection.alias

    configuratie = {
        "reclamatie": (2, ("Comenzi", "QA")),
        "intrebare": (2, ("Suport clienti", "Comenzi")),
        "review": (4, ("QA", "Administratie")),
        "cerere": (4, ("Comenzi", "Administratie", "Angajari")),
        "programare": (0, ("Suport clienti", "Administratie")),
    }

    for nume_tip, (minim_zile, nume_departamente) in configuratie.items():
        tip_mesaj, _ = TipMesaj.objects.using(db_alias).get_or_create(
            nume=nume_tip
        )

        tip_mesaj.minim_zile_asteptare = minim_zile
        tip_mesaj.save(
            using=db_alias,
            update_fields=["minim_zile_asteptare"]
        )

        departamente = []

        for nume_departament in nume_departamente:
            departament, _ = Departament.objects.using(db_alias).get_or_create(
                nume=nume_departament
            )
            departamente.append(departament)

        tip_mesaj.departamente.set(departamente)


class Migration(migrations.Migration):

    dependencies = [
        ("website_magazin", "0004_departament_tipmesaj"),
    ]

    operations = [
        migrations.AddField(
            model_name="tipmesaj",
            name="minim_zile_asteptare",
            field=models.PositiveSmallIntegerField(
                default=0,
                help_text="Numarul minim de zile de asteptare pentru acest tip de mesaj.",
                validators=[
                    django.core.validators.MinValueValidator(0),
                    django.core.validators.MaxValueValidator(30),
                ],
            ),
        ),
        migrations.AddConstraint(
            model_name="tipmesaj",
            constraint=models.CheckConstraint(
                condition=models.Q(minim_zile_asteptare__lte=30),
                name="tip_mesaj_minim_zile_max_30",
            ),
        ),
        migrations.RunPython(
            populeaza_date_initiale,
            migrations.RunPython.noop,
        ),
    ]
