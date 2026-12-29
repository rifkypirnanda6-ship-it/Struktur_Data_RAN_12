"""
Bagian C — Hash Table (35%)
Dikerjakan oleh: Novisen Sukmawati (2603061011)
"""

import random
import string


class HashTable:
    """Implementasi Hash Table dengan penanganan collision secara chaining."""

    def __init__(self, kapasitas: int = 16, rehashing: bool = False, batas_beban: float = 0.75):
        self.kapasitas = kapasitas
        self.rehashing = rehashing
        self.batas_beban = batas_beban
        self.tabel = [[] for _ in range(kapasitas)]
        self.jumlah_data = 0

    def _hash(self, kunci: str) -> int:
        """Hash function buatan sendiri (polynomial rolling hash) untuk kunci string."""
        h = 0
        for karakter in kunci:
            h = (h * 31 + ord(karakter)) % self.kapasitas
        return h

    def _rehash(self) -> None:
        """Memperbesar kapasitas tabel dua kali lipat dan memindahkan seluruh entri."""
        entri_lama = [pasangan for rantai in self.tabel for pasangan in rantai]
        self.kapasitas *= 2
        self.tabel = [[] for _ in range(self.kapasitas)]
        self.jumlah_data = 0
        for kunci, nilai in entri_lama:
            self.simpan(kunci, nilai)

    def simpan(self, kunci: str, nilai) -> None:
        """Menyimpan pasangan (kunci, nilai) atau memperbarui nilai jika kunci sudah ada."""
        indeks = self._hash(kunci)
        rantai = self.tabel[indeks]
        for i, (k, _) in enumerate(rantai):
            if k == kunci:
                rantai[i] = (kunci, nilai)
                return

        rantai.append((kunci, nilai))
        self.jumlah_data += 1

        if self.rehashing and (self.jumlah_data / self.kapasitas) > self.batas_beban:
            self._rehash()

    def ambil(self, kunci: str, hitung_perbandingan: bool = False):
        """Mengambil nilai berdasarkan kunci, atau None jika tidak ditemukan."""
        indeks = self._hash(kunci)
        rantai = self.tabel[indeks]
        perbandingan = 0
        for k, v in rantai:
            perbandingan += 1
            if k == kunci:
                return (v, perbandingan) if hitung_perbandingan else v
        return (None, perbandingan) if hitung_perbandingan else None

    def hapus(self, kunci: str) -> bool:
        """Menghapus pasangan berdasarkan kunci; mengembalikan True jika berhasil."""
        indeks = self._hash(kunci)
        rantai = self.tabel[indeks]
        for i, (k, _) in enumerate(rantai):
            if k == kunci:
                rantai.pop(i)
                self.jumlah_data -= 1
                return True
        return False


def uji_hash_table() -> None:
    """Menguji operasi simpan, ambil, dan hapus pada HashTable (hasil vs harapan)."""
    print("=== Pengujian Bagian C: HashTable (Chaining) ===")
    ht = HashTable(kapasitas=4, rehashing=False)

    ht.simpan("apel", 100)
    ht.simpan("jeruk", 200)
    ht.simpan("mangga", 300)
    ht.simpan("pisang", 400)
    ht.simpan("anggur", 500)  # Memicu collision karena kapasitas=4

    print(f"Ambil 'apel'         -> Hasil: {ht.ambil('apel')} | Harapan: 100")
    print(f"Ambil 'anggur'       -> Hasil: {ht.ambil('anggur')} | Harapan: 500")
    print(f"Ambil 'durian' (tdk) -> Hasil: {ht.ambil('durian')} | Harapan: None")

    # Perbarui nilai kunci yang sudah ada
    ht.simpan("apel", 150)
    print(f"Update 'apel' = 150  -> Hasil: {ht.ambil('apel')} | Harapan: 150")

    # Hapus kunci yang ada dan yang tidak ada
    status_hapus = ht.hapus("mangga")
    print(f"Hapus 'mangga'       -> Status: {status_hapus} (Harapan: True) | Ambil 'mangga': {ht.ambil('mangga')} (Harapan: None)")
    status_hapus_gagal = ht.hapus("durian")
    print(f"Hapus 'durian' (tdk) -> Status: {status_hapus_gagal} | Harapan: False")
    print(f"Jumlah data akhir    -> Hasil: {ht.jumlah_data} | Harapan: 4")


def buat_kunci_acak(jumlah: int = 1000, panjang: int = 8, seed: int = 42) -> list[str]:
    """Membuat daftar kunci string acak unik sebanyak `jumlah` dengan panjang `panjang` huruf."""
    rng = random.Random(seed)
    kunci_set = set()
    hasil = []
    while len(hasil) < jumlah:
        k = "".join(rng.choices(string.ascii_lowercase, k=panjang))
        if k not in kunci_set:
            kunci_set.add(k)
            hasil.append(k)
    return hasil


def eksperimen_faktor_beban() -> list[dict]:
    """
    Mengisi HashTable dengan 1.000 kunci string acak pada faktor beban 0.25, 0.5, 1, dan 2
    (kapasitas 4000, 2000, 1000, 500) tanpa rehashing, lalu mencatat statistik collision.
    """
    jumlah_kunci = 1000
    kunci_acak = buat_kunci_acak(jumlah=jumlah_kunci, panjang=8, seed=42)
    konfigurasi = [
        (0.25, 4000),
        (0.50, 2000),
        (1.00, 1000),
        (2.00, 500),
    ]

    hasil_eksperimen = []
    print("\n=== Eksperimen Bagian C: Pengaruh Faktor Beban (1.000 Kunci String Acak, Tanpa Rehashing) ===")
    header = (
        f"{'Faktor Beban':>12} | {'Kapasitas':>9} | {'Slot Terisi':>11} | "
        f"{'Collision':>9} | {'Rantai Terpanjang':>17} | {'Rata2 Perbandingan':>18}"
    )
    print(header)
    print("-" * len(header))

    for faktor_beban, kapasitas in konfigurasi:
        ht = HashTable(kapasitas=kapasitas, rehashing=False)
        for idx, k in enumerate(kunci_acak):
            ht.simpan(k, idx)

        slot_terisi = sum(1 for rantai in ht.tabel if len(rantai) > 0)
        jumlah_collision = ht.jumlah_data - slot_terisi
        rantai_terpanjang = max(len(rantai) for rantai in ht.tabel)

        total_perbandingan = 0
        for k in kunci_acak:
            _, perbandingan = ht.ambil(k, hitung_perbandingan=True)
            total_perbandingan += perbandingan
        rata_perbandingan = total_perbandingan / jumlah_kunci

        print(
            f"{faktor_beban:>12.2f} | {kapasitas:>9} | {slot_terisi:>11} | "
            f"{jumlah_collision:>9} | {rantai_terpanjang:>17} | {rata_perbandingan:>18.3f}"
        )
        hasil_eksperimen.append({
            "faktor_beban": faktor_beban,
            "kapasitas": kapasitas,
            "slot_terisi": slot_terisi,
            "collision": jumlah_collision,
            "rantai_terpanjang": rantai_terpanjang,
            "rata_perbandingan": rata_perbandingan,
        })

    return hasil_eksperimen


if __name__ == "__main__":
    uji_hash_table()
    eksperimen_faktor_beban()
