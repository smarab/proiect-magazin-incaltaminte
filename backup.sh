#!/bin/bash

set -e

# LABORATORUL 6 - TASK 2 - CERINTA 1 - configurare backup
DB_NAME="komfortschuhe_db"
DB_USER="komfortschuhe_user"
DB_HOST="127.0.0.1"
DB_PORT="5432"

BACKUP_DIR="backup"
BACKUP_FILE="$BACKUP_DIR/backup_$(date +%Y%m%d_%H%M%S).sql"

# LABORATORUL 6 - TASK 2 - CERINTA 1 - creare director
mkdir -p "$BACKUP_DIR"

# LABORATORUL 6 - TASK 2 - CERINTA 1 - exportare tabele proprii
pg_dump \
    --host="$DB_HOST" \
    --port="$DB_PORT" \
    --username="$DB_USER" \
    --dbname="$DB_NAME" \
    --password \
    --data-only \
    --column-inserts \
    --table=website_magazin_brand \
    --table=website_magazin_categorie \
    --table=website_magazin_colectie \
    --table=website_magazin_departament \
    --table=website_magazin_instructiuneintretinere \
    --table=website_magazin_material \
    --table=website_magazin_produs \
    --table=website_magazin_produs_materiale \
    --table=website_magazin_tipmesaj \
    --table=website_magazin_tipmesaj_departamente \
    --file="$BACKUP_FILE"

# LABORATORUL 6 - TASK 2 - CERINTA 1 - afisare rezultat
echo "Backup creat cu succes: $BACKUP_FILE"
