#!/bin/bash
# Tugas 11 - Script Otomasi Perusahaan
#
set -euo pipefail

LOG_FILE="/opt/provision/provision.log"
SOURCE_DIR="/data/penting"
BACKUP_DIR="/data/backup"
CRON_FILE="/etc/cron.d/automatic-backup"

log() {
    echo "$(date '+%Y-%m-%d %H:%M:%S') - $*" | tee -a "$LOG_FILE"
}

backup() {
    local timestamp destination source_file
    timestamp="$(date '+%Y%m%d-%H%M%S')"
    destination="$BACKUP_DIR/backup-$timestamp"
    source_file="$(find "$SOURCE_DIR" -type f -print -quit)"

    if [[ -z "$source_file" ]]; then
        log "Backup dilewati: belum ada file di $SOURCE_DIR"
        return 0
    fi

    mkdir -p "$destination"
    if rsync -a "$SOURCE_DIR"/ "$destination"/ >> "$LOG_FILE" 2>&1; then
        log "Backup berhasil: $destination"
    else
        log "Backup gagal: $destination"
        return 1
    fi
}

mkdir -p "$SOURCE_DIR" "$BACKUP_DIR"

if [[ "${1:-}" == "--backup" ]]; then
    backup
    exit 0
fi

if [[ "$#" -ne 0 ]]; then
    log "Argumen tidak dikenal: $1"
    exit 2
fi

log "Provisioning dimulai - simulasi VM baru menyala"
cat > "$CRON_FILE" <<'CRON'
* * * * * root /opt/provision/provision.sh --backup >/dev/null 2>&1
CRON
chmod 0644 "$CRON_FILE"
log "Backup terjadwal setiap menit: $SOURCE_DIR ke $BACKUP_DIR"
log "Menjalankan cron di foreground agar container tetap aktif"

exec cron -f
