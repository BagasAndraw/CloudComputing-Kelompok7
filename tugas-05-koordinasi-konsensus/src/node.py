"""
Tugas 5 - Simulasi Node untuk Bully Algorithm

Infrastruktur jaringan (socket server/client) sudah disediakan.
Logika Bully Algorithm (bagian # TODO) harus kalian lengkapi sendiri.

Contoh menjalankan (5 terminal terpisah):
    python3 node.py --id 1 --port 5001 --peers 5002,5003,5004,5005
    python3 node.py --id 2 --port 5002 --peers 5001,5003,5004,5005
    ... dst untuk id 3, 4, 5
"""

import argparse
import socket
import threading
import time

ELECTION_TIMEOUT = 2.0  # detik menunggu balasan OK sebelum menyatakan diri leader


class Node:
    def __init__(self, node_id: int, port: int, peers: dict):
        self.node_id = node_id
        self.port = port
        # peers: dict {peer_id: peer_port} untuk semua node LAIN
        self.peers = peers
        self.leader_id = None
        self.lock = threading.Lock()
        # Diset oleh on_message("OK") dan dapat ditunggu oleh TODO 2.
        # TODO 2 perlu memanggil clear() sebelum memulai election baru.
        # threading.Event menyediakan sinkronisasi aman antar-thread.
        self.ok_received = threading.Event()
        self.election_lock = threading.Lock()
        self.election_changed = threading.Condition(self.lock)

    # ---------- Infrastruktur jaringan (SUDAH LENGKAP, jangan diubah) ----------

    def start_server(self):
        server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server.bind(("localhost", self.port))
        server.listen()
        print(f"[Node {self.node_id}] Listening di port {self.port}")
        while True:
            conn, _ = server.accept()
            threading.Thread(
                target=self.handle_connection, args=(conn,), daemon=True
            ).start()

    def handle_connection(self, conn: socket.socket):
        with conn:
            data = conn.recv(1024).decode()
            if not data:
                return
            sender_id, msg_type = data.split(":")
            self.on_message(int(sender_id), msg_type)

    def send_message(self, target_port: int, msg_type: str) -> bool:
        """Kirim pesan ke node lain. Return False jika node target tidak merespons (dianggap mati)."""
        try:
            with socket.create_connection(("localhost", target_port), timeout=1.0) as s:
                s.sendall(f"{self.node_id}:{msg_type}".encode())
            return True
        except (ConnectionRefusedError, socket.timeout, OSError):
            return False

    # ---------- Logika Bully Algorithm (LENGKAPI BAGIAN INI) ----------

    def on_message(self, sender_id: int, msg_type: str):
        """Dipanggil setiap kali node ini menerima pesan dari node lain."""
        if msg_type == "ELECTION":
            print(f"[Node {self.node_id}] Menerima ELECTION dari node {sender_id}")
            if self.node_id > sender_id:
                sender_port = self.peers.get(sender_id)
                if sender_port is None:
                    print(
                        f"[Node {self.node_id}] Tidak mengenali peer node {sender_id}; OK tidak dikirim"
                    )
                    return

                self.send_message(sender_port, "OK")
                # start_election dapat menunggu ELECTION_TIMEOUT pada TODO 2.
                # Jalankan terpisah agar thread penerima pesan tetap tersedia.
                threading.Thread(target=self.start_election, daemon=True).start()
            return

        if msg_type == "OK":
            if sender_id > self.node_id:
                # Event aman diset dari thread koneksi dan dapat ditunggu TODO 2.
                with self.election_changed:
                    self.ok_received.set()
                    self.election_changed.notify_all()
                print(
                    f"[Node {self.node_id}] Menerima OK dari node lebih tinggi {sender_id}"
                )
            else:
                print(
                    f"[Node {self.node_id}] Mengabaikan OK dari node yang tidak lebih tinggi ({sender_id})"
                )
            return

        if msg_type == "COORDINATOR":
            with self.election_changed:
                self.leader_id = sender_id
                self.election_changed.notify_all()
            print(f"[Node {self.node_id}] Leader baru: node {sender_id}")
            return

        print(
            f"[Node {self.node_id}] Mengabaikan jenis pesan tidak dikenal '{msg_type}' dari node {sender_id}"
        )

    def start_election(self):
        """Dipanggil saat node ini mendeteksi leader tidak ada / tidak merespons."""
        # Pemicu bersamaan berbagi satu putaran agar sinyal OK tidak terhapus.
        if not self.election_lock.acquire(blocking=False):
            return
        try:
            with self.lock:
                self.leader_id = None
                self.ok_received.clear()

            higher = {
                pid: port for pid, port in self.peers.items() if pid > self.node_id
            }
            if not higher:
                self.declare_leader()
                return

            for pid, port in higher.items():
                print(f"[Node {self.node_id}] Kirim ELECTION ke node {pid}")
                if not self.send_message(port, "ELECTION"):
                    print(f"[Node {self.node_id}] Node {pid} tidak terjangkau")

            def has_coordinator():
                return self.leader_id is not None and self.leader_id > self.node_id

            with self.election_changed:
                self.election_changed.wait_for(
                    lambda: self.ok_received.is_set() or has_coordinator(),
                    timeout=ELECTION_TIMEOUT,
                )
                if has_coordinator():
                    return
                if self.ok_received.is_set():
                    if not self.election_changed.wait_for(
                        has_coordinator, timeout=ELECTION_TIMEOUT
                    ):
                        print(f"[Node {self.node_id}] Timeout menunggu COORDINATOR")
                    return

            self.declare_leader()
        finally:
            self.election_lock.release()

    def declare_leader(self):
        """Node ini menyatakan dirinya leader dan memberi tahu semua node lain."""
        # Jangan menimpa koordinator ber-ID lebih tinggi yang sudah diketahui,
        # atau mengulang broadcast jika fungsi ini terpanggil lagi.
        with self.lock:
            if self.leader_id == self.node_id:
                return
            if self.leader_id is not None and self.leader_id > self.node_id:
                return
            self.leader_id = self.node_id

        print(f"[Node {self.node_id}] Menjadi leader")
        for peer_id, peer_port in sorted(self.peers.items()):
            if peer_id == self.node_id:
                continue
            if not self.send_message(peer_port, "COORDINATOR"):
                print(
                    f"[Node {self.node_id}] COORDINATOR tidak terkirim ke node {peer_id} (tidak terjangkau)"
                )

    def monitor_leader(self):
        """Memantau leader dan memicu election jika leader tidak aktif."""
        while True:
            time.sleep(3)

            # Jangan memulai election jika election sedang berlangsung.
            if self.election_lock.locked():
                continue

            # Baca leader_id dengan aman.
            with self.lock:
                current_leader = self.leader_id

            # Node yang menjadi leader tidak perlu memeriksa dirinya sendiri.
            if current_leader == self.node_id:
                continue

            # Jika belum mengetahui leader, mulai election.
            if current_leader is None:
                self.start_election()
                continue

            leader_port = self.peers.get(current_leader)

            try:
                if leader_port is None:
                    raise OSError("Port leader tidak ditemukan")

                # Periksa apakah leader masih dapat dihubungi.
                with socket.create_connection(("localhost", leader_port), timeout=1.0):
                    pass

            except OSError:
                # Pastikan leader belum berubah selama pemeriksaan.
                with self.lock:
                    leader_unchanged = self.leader_id == current_leader

                if leader_unchanged and not self.election_lock.locked():
                    print(
                        f"[Node {self.node_id}] "
                        f"Leader {current_leader} tidak terjangkau. "
                        "Memulai election ulang."
                    )

                    self.start_election()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--id", type=int, required=True)
    parser.add_argument("--port", type=int, required=True)
    parser.add_argument(
        "--peers",
        type=str,
        required=True,
        help="daftar port peer dipisah koma, mis. 5002,5003,5004,5005",
    )
    args = parser.parse_args()

    # Asumsi konvensi port: id N selalu di port 5000+N (lihat contoh perintah di README).
    peer_ports = [int(p) for p in args.peers.split(",")]
    peers = {port - 5000: port for port in peer_ports}

    node = Node(args.id, args.port, peers)

    threading.Thread(target=node.start_server, daemon=True).start()
    threading.Thread(target=node.monitor_leader, daemon=True).start()

    time.sleep(1)  # beri waktu semua node lain start dulu sebelum election awal
    node.start_election()

    while True:
        time.sleep(60)


if __name__ == "__main__":
    main()
