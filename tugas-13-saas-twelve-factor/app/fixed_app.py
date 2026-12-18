"""
Tugas 13 - Contoh aplikasi setelah perbaikan Factor III (Config).

Kredensial, endpoint, dan lokasi log dapat dikonfigurasi melalui
environment variable agar aplikasi lebih portabel antar lingkungan.
"""

import os
from pathlib import Path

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

LOG_PATH = Path(
    os.environ.get("LOG_PATH", "").strip() or "logs/app.log"
)


def kirim_notifikasi_pembayaran(user_id, jumlah):
    """Kirim notifikasi dengan endpoint dan key dari konfigurasi lingkungan."""
    response = requests.post(
        PAYMENT_API_URL,
        headers={"Authorization": f"Bearer {PAYMENT_API_KEY}"},
        json={"user_id": user_id, "jumlah": jumlah},
    )
    return response.status_code


def catat_log(pesan):
    """Menulis pesan ke file log dengan path yang portabel."""
    try:
        LOG_PATH.parent.mkdir(parents=True, exist_ok=True)

        with LOG_PATH.open("a", encoding="utf-8") as f:
            f.write(pesan + "\n")

    except OSError as e:
        raise RuntimeError(
            f"Gagal menulis file log: {LOG_PATH}"
        ) from e


if __name__ == "__main__":
    print("Aplikasi dimulai; konfigurasi wajib berhasil dibaca.")
    catat_log("Aplikasi dimulai")
