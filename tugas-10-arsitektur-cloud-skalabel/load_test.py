"""
Tugas 10 - Load Test Sederhana

Mengirim banyak request konkuren ke Load Balancer (http://localhost:8080)
dan menghitung berapa kali masing-masing instance app menangani request,
untuk membuktikan distribusi beban.
"""

import urllib.request
import threading
import time
from collections import Counter

TARGET_URL = "http://localhost:8080/"
TOTAL_REQUESTS = 300
CONCURRENCY = 30

hasil = Counter()
lock = threading.Lock()


def kirim_request():
    try:
        with urllib.request.urlopen(TARGET_URL, timeout=5) as resp:
            body = resp.read().decode()
            instance_id = body.strip().split(":")[-1].strip()
            if instance_id not in {"app1", "app2", "app3", "app4"}:
                raise ValueError(f"ID instance tidak dikenali: {body!r}")
            with lock:
                hasil[instance_id] += 1
    except Exception:
        with lock:
            hasil["ERROR"] += 1


def main():
    print(f"Mengirim {TOTAL_REQUESTS} request dengan concurrency {CONCURRENCY} ...")
    start = time.time()

    for batch_start in range(0, TOTAL_REQUESTS, CONCURRENCY):
        threads = []
        batch_size = min(CONCURRENCY, TOTAL_REQUESTS - batch_start)
        for _ in range(batch_size):
            thread = threading.Thread(target=kirim_request)
            threads.append(thread)
            thread.start()
        for thread in threads:
            thread.join()

    durasi = time.time() - start
    print(f"\nSelesai dalam {durasi:.2f} detik")
    berhasil = sum(
        jumlah for instance_id, jumlah in hasil.items() if instance_id != "ERROR"
    )
    gagal = hasil["ERROR"]
    print(f"Total request: {TOTAL_REQUESTS}")
    print(f"Request berhasil: {berhasil}")
    print(f"Request gagal: {gagal}")
    print("Distribusi request per instance:")
    for instance_id, jumlah in hasil.most_common():
        if instance_id != "ERROR":
            print(f"  {instance_id}: {jumlah} request")
    if gagal:
        print(f"  ERROR: {gagal} request")


if __name__ == "__main__":
    main()
