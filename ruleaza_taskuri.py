
# LABORATORUL 9 - TASK 3
import schedule
import time
import django
import os
import sys
# LABORATORUL 9 - TASK 4
from datetime import datetime
from calendar import monthrange

# LABORATORUL 9 - TASK 3 - initializare proiect django
os.environ.setdefault(
    "DJANGO_SETTINGS_MODULE",
    "proiect_magazin_incaltaminte.settings"
)
django.setup()

from django.conf import settings
from website_magazin import tasks


# LABORATORUL 9 - TASK 4 - configurare zi lunara
def seteaza_zi_lunara(self, decalaj):
    self.unit = "days"
    self.unit_custom = "months"
    self.decalaj_zi = decalaj
    return self


# LABORATORUL 9 - TASK 4 - proprietati zile lunare
schedule.Job.ultima_zi = property(
    lambda self: seteaza_zi_lunara(self, 0)
)

schedule.Job.penultima_zi = property(
    lambda self: seteaza_zi_lunara(self, 1)
)


# LABORATORUL 9 - TASK 4 - salvare functie initiala
schedule_next_run_initial = schedule.Job._schedule_next_run


# LABORATORUL 9 - TASK 4 - programare lunara personalizata
def schedule_next_run_custom(self):

    if getattr(self, "unit_custom", None) == "months":

        data_curenta = datetime.now()
        ora = self.at_time or datetime.min.time()

        if self.last_run is None:
            anul = data_curenta.year
            luna = data_curenta.month
        else:
            anul = self.last_run.year
            luna = self.last_run.month + self.interval

        while True:

            anul += (luna - 1) // 12
            luna = (luna - 1) % 12 + 1

            zi = monthrange(anul, luna)[1] - self.decalaj_zi

            data_programata = datetime.combine(
                datetime(anul, luna, zi).date(),
                ora
            )

            if data_programata > data_curenta:
                self.next_run = data_programata
                break

            luna += self.interval

    else:
        schedule_next_run_initial(self)


# LABORATORUL 9 - TASK 4 - suprascriere functie programare
schedule.Job._schedule_next_run = schedule_next_run_custom


# LABORATORUL 9 - TASK 3 - programare taskuri
def run_scheduler():

    # LABORATORUL 9 - TASK 3, CERINTA 1 - programare stergere utilizatori
    schedule.every(settings.INTERVAL_STERGERE_UTILIZATORI).minutes.do(
        tasks.sterge_utilizatori_neconfirmati
    )

    # LABORATORUL 9 - TASK 3, CERINTA 2 - programare newsletter
    getattr(schedule.every(), settings.ZI_NEWSLETTER).at(
        settings.ORA_NEWSLETTER
    ).do(tasks.trimite_newsletter)


    # LABORATORUL 9 - TASK 3, CERINTA 3.A - programare verificare stoc
    schedule.every(settings.INTERVAL_VERIFICARE_STOC).minutes.do(
        tasks.verifica_stoc_redus
    )

    # LABORATORUL 9 - TASK 3, CERINTA 3.B - programare raport imagini
    getattr(schedule.every(), settings.ZI_RAPORT_IMAGINI).at(
        settings.ORA_RAPORT_IMAGINI
    ).do(tasks.raport_produse_fara_imagine)

    # LABORATORUL 9 - TASK 4 - programare arhivare accesari
    getattr(schedule.every(settings.INTERVAL_ARHIVARE_LUNI), settings.ZI_ARHIVARE).at(
        settings.ORA_ARHIVARE
    ).do(tasks.arhiveaza_accesari)

    # LABORATORUL 9 - TASK 5 - CERINTA 9: verificare zilnica profiluri
    schedule.every().day.do(tasks.verifica_profiluri_incomplete)

    # LABORATORUL 11 - TASK 2, CERINTA 1: verificare feedback
    schedule.every().minute.do(tasks.trimite_feedback)


    # LABORATORUL 9 - TASK 3 - afisare taskuri programate
    print(schedule.jobs)

    # LABORATORUL 9 - TASK 3 - executare taskuri programate
    while True:
        schedule.run_pending()
        time.sleep(1)


# LABORATORUL 9 - TASK 3 - pornire scheduler
if __name__ == "__main__":
    try:
        run_scheduler()
    except KeyboardInterrupt:
        print("Scheduler oprit manual.")
        sys.exit()
