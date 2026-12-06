# === Stage 46: Ротация резервных копий ===
# Project: SailLog
import os
import shutil
import glob
from datetime import datetime

DATA_DIR = "data"
BACKUP_DIR = "data/backups"
MAX_BACKUPS = 5


def ensure_backup_dir():
    os.makedirs(BACKUP_DIR, exist_ok=True)


def backup_data_file(source_path, max_keep=MAX_BACKUPS):
    if not os.path.isfile(source_path):
        return None
    ensure_backup_dir()
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_path = os.path.join(BACKUP_DIR, f"{os.path.basename(source_path)}.{timestamp}.bak")
    shutil.copy2(source_path, backup_path)
    prune_backups(backup_dir=BACKUP_DIR, max_keep=max_keep)
    return backup_path


def prune_backups(backup_dir, max_keep):
    if not os.path.isdir(backup_dir):
        return
    backups = sorted(glob.glob(os.path.join(backup_dir, "*.bak")))
    for old in backups[max_keep:]:
        os.remove(old)


def list_backups(backup_dir):
    if not os.path.isdir(backup_dir):
        return []
    backups = glob.glob(os.path.join(backup_dir, "*.bak"))
    return sorted(backups, key=lambda p: os.path.getmtime(p), reverse=True)


def restore_backup(backup_path, target_path):
    if not os.path.isfile(backup_path):
        return False
    ensure_backup_dir()
    shutil.copy2(backup_path, target_path)
    return True


def delete_last_backup(backup_dir):
    backups = list_backups(backup_dir)
    if not backups:
        return False
    os.remove(backups[0])
    return True


if __name__ == "__main__":
    demo = os.path.join(DATA_DIR, "data.json")
    print("Backup directory:", BACKUP_DIR)
    print("Max backups kept:", MAX_BACKUPS)
