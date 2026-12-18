"""
Tugas 6 - Simulasi Chord DHT (single-process, tanpa jaringan sungguhan)

Fungsi hashing & struktur data ring sudah disediakan.
Lengkapi TODO untuk lookup(), join(), dan leave().
"""

import hashlib

M_BITS = 8               # ruang identifier 0..255 (disederhanakan dari Chord asli yang pakai 160-bit)
RING_SIZE = 2 ** M_BITS


def hash_id(key: str) -> int:
    """Hash string (ID node atau ID kurir) ke ruang identifier 0..RING_SIZE-1."""
    digest = hashlib.sha1(key.encode()).digest()
    return int.from_bytes(digest, "big") % RING_SIZE


class ChordRing:
    def __init__(self):
        # node_id (hasil hash) -> alamat IP node tersebut
        self.nodes: dict[int, str] = {}
        # key kurir (hasil hash) -> IP kurir yang disimpan node yang bertanggung jawab
        self.data: dict[int, tuple[str, str]] = {}  # hash -> (kurir_id, ip_kurir)

    def join(self, node_name: str, node_ip: str):
        """Menambahkan node baru dan memperbarui tanggung jawab key."""
        node_id = hash_id(node_name)

        if node_id in self.nodes:
            raise ValueError(f"Node dengan ID {node_id} sudah terdaftar")

        old_successors = {}

        if self.nodes:
            for key_hash in self.data:
                old_successors[key_hash] = self.find_successor(key_hash)

        self.nodes[node_id] = node_ip

        print(
            f"[JOIN] Node '{node_name}' " f"(id={node_id}) bergabung, alamat {node_ip}"
        )

        print(f"[RING] Node aktif: {sorted(self.nodes)}")

        moved_count = 0

        for key_hash, (kurir_id, ip_kurir) in self.data.items():
            old_node = old_successors.get(key_hash)
            new_node = self.find_successor(key_hash)

            if old_node != new_node:
                print(
                    f"[MOVE] {kurir_id} (hash={key_hash}), "
                    f"IP {ip_kurir}: node {old_node} "
                    f"-> node {new_node}"
                )
                moved_count += 1

        print(f"[JOIN] Total mapping berpindah: {moved_count}")

    def leave(self, node_name: str):
        """Keluarkan sebuah node dari ring. Data yang dipegangnya harus
        berpindah ke successor-nya."""
        node_id = hash_id(node_name)

        if not self.nodes:
            raise ValueError("Ring kosong; tidak ada node yang dapat keluar")

        if node_id not in self.nodes:
            raise ValueError(f"Node '{node_name}' (id={node_id}) tidak ditemukan di ring")

        affected_keys = [
            key_hash
            for key_hash in self.data
            if self.find_successor(key_hash) == node_id
        ]

        del self.nodes[node_id]

        print(f"[LEAVE] Node '{node_name}' (id={node_id}) keluar dari ring")
        print(f"[RING] Node aktif: {sorted(self.nodes)}")

        if not self.nodes:
            if affected_keys:
                print(
                    f"[LEAVE] Ring kini kosong; {len(affected_keys)} mapping "
                    "tidak lagi memiliki node successor"
                )
            print("[LEAVE] Total mapping berpindah: 0")
            return

        moved_count = 0
        for key_hash in affected_keys:
            kurir_id, ip_kurir = self.data[key_hash]
            new_node = self.find_successor(key_hash)
            print(
                f"[MOVE] {kurir_id} (hash={key_hash}), "
                f"IP {ip_kurir}: node {node_id} -> node {new_node}"
            )
            moved_count += 1

        print(f"[LEAVE] Total mapping berpindah: {moved_count}")

    def find_successor(self, key_hash: int) -> int:
        """Cari node_id dengan nilai hash TERKECIL yang >= key_hash
        (successor menurut aturan Chord). Jika tidak ada, wrap-around
        ke node dengan hash terkecil di ring (karena ring melingkar)."""
        node_ids = sorted(self.nodes.keys())
        if not node_ids:
            raise ValueError("Cannot find a successor in an empty Chord ring")

        for node_id in node_ids:
            if node_id >= key_hash:
                return node_id

        # Key berada setelah node terbesar; successor-nya adalah node terkecil.
        return node_ids[0]

    def register_kurir(self, kurir_id: str, ip_kurir: str):
        """Simpan mapping ID Kurir -> IP di node yang bertanggung jawab."""
        key_hash = hash_id(kurir_id)
        node_id = self.find_successor(key_hash)
        if not self.nodes.get(node_id):
            raise ValueError(f"Node {node_id} tidak tersedia")

        # Satu slot per hash. Hanya kurir yang sama boleh memperbarui IP.
        existing = self.data.get(key_hash)
        if existing is not None and existing[0] != kurir_id:
            raise ValueError(f"Hash {key_hash} sudah dipakai kurir lain")

        self.data[key_hash] = (kurir_id, ip_kurir)
        print(f"[REGISTER] {kurir_id} (hash={key_hash}) -> node {node_id}, IP {ip_kurir}")

    def lookup(self, kurir_id: str) -> str | None:
        """Cari alamat IP terkini untuk sebuah ID Kurir."""
        key_hash = hash_id(kurir_id)
        node_id = self.find_successor(key_hash)
        entry = self.data.get(key_hash)
        if entry is None or entry[0] != kurir_id:
            return None
        return entry[1]


def main():
    ring = ChordRing()

    # Skenario awal: 4 node bergabung
    ring.join("node-jakarta-1", "10.0.0.1")
    ring.join("node-jakarta-2", "10.0.0.2")
    ring.join("node-bandung-1", "10.0.0.3")
    ring.join("node-surabaya-1", "10.0.0.4")

    # Daftarkan beberapa kurir
    ring.register_kurir("kurir-001", "192.168.1.10")
    ring.register_kurir("kurir-002", "192.168.1.11")
    ring.register_kurir("kurir-003", "192.168.1.12")

    print("\n--- Lookup sebelum perubahan topologi ---")
    print("kurir-001 ->", ring.lookup("kurir-001"))
    print("kurir-002 ->", ring.lookup("kurir-002"))

    print("\n--- Node baru bergabung ---")
    ring.join("node-medan-1", "10.0.0.5")
    print("kurir-001 ->", ring.lookup("kurir-001"))

    print("\n--- Sebuah node keluar ---")
    ring.leave("node-jakarta-1")
    print("kurir-001 ->", ring.lookup("kurir-001"))
    print("kurir-002 ->", ring.lookup("kurir-002"))


if __name__ == "__main__":
    main()
