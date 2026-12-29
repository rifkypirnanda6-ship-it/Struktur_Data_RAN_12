"""
Bagian C — Hash Table (35%)
Dikerjakan oleh: Novisen Sukmawati (2603061011)
"""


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


if __name__ == "__main__":
    uji_hash_table()
