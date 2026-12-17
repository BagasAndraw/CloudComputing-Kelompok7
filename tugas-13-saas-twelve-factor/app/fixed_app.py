"""
Tugas 13 - Contoh aplikasi setelah perbaikan Factor III (Config).

Kredensial dan endpoint disediakan melalui environment variable. Path log
dipertahankan dari contoh awal agar dapat diperbaiki pada kontribusi Andra.
"""

import os

import requests


def required_env(name: str) -> str:
    """Ambil konfigurasi wajib tanpa mencetak atau menyediakan nilai default."""
    value = os.environ.get(name)
    if value is None or not value.strip():
        raise RuntimeError(f"Environment variable {name} wajib diatur.")
    return value.strip()


DATABASE_URL = required_env("DATABASE_URL")
PAYMENT_API_KEY = required_env("PAYMENT_API_KEY")
PAYMENT_API_URL = required_env("PAYMENT_API_URL")

LOG_PATH = "/Users/developer-a/foodgo/logs/app.log"


def kirim_notifikasi_pembayaran(user_id, jumlah):
    """Kirim notifikasi dengan endpoint dan key dari konfigurasi lingkungan."""
    response = requests.post(
        PAYMENT_API_URL,
        headers={"Authorization": f"Bearer {PAYMENT_API_KEY}"},
        json={"user_id": user_id, "jumlah": jumlah},
    )
    return response.status_code


def catat_log(pesan):
    with open(LOG_PATH, "a") as f:
        f.write(pesan + "\n")


if __name__ == "__main__":
    print("Aplikasi dimulai; konfigurasi wajib berhasil dibaca.")
    catat_log("Aplikasi dimulai")
