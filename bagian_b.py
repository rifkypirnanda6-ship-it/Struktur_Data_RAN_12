"""
Bagian B — Linked List (35%)
Dikerjakan oleh: Aprilinusdi Aril (2603061013)
"""


class Simpul:
    """Representasi satu node pada Linked List."""

    def __init__(self, nilai):
        self.nilai = nilai
        self.berikutnya = None


class SenaraiBerantai:
    """Implementasi Singly Linked List dengan pointer kepala."""

    def __init__(self):
        self.kepala = None

    def sisip_di_awal(self, nilai) -> None:
        """Menyisipkan simpul baru di awal senarai."""
        simpul_baru = Simpul(nilai)
        simpul_baru.berikutnya = self.kepala
        self.kepala = simpul_baru

    def sisip_di_akhir(self, nilai) -> None:
        """Menyisipkan simpul baru di akhir senarai."""
        simpul_baru = Simpul(nilai)
        if self.kepala is None:
            self.kepala = simpul_baru
            return

        sekarang = self.kepala
        while sekarang.berikutnya is not None:
            sekarang = sekarang.berikutnya
        sekarang.berikutnya = simpul_baru

    def hapus(self, nilai) -> bool:
        """Menghapus simpul pertama yang memiliki nilai tertentu."""
        if self.kepala is None:
            return False

        if self.kepala.nilai == nilai:
            self.kepala = self.kepala.berikutnya
            return True

        sekarang = self.kepala
        while sekarang.berikutnya is not None:
            if sekarang.berikutnya.nilai == nilai:
                sekarang.berikutnya = sekarang.berikutnya.berikutnya
                return True
            sekarang = sekarang.berikutnya
        return False

    def cari(self, nilai) -> bool:
        """Mencari apakah nilai ada di dalam senarai."""
        sekarang = self.kepala
        while sekarang is not None:
            if sekarang.nilai == nilai:
                return True
            sekarang = sekarang.berikutnya
        return False

    def ambil(self, indeks: int):
        """Mengambil nilai pada indeks tertentu, atau None bila di luar rentang."""
        if indeks < 0:
            return None

        sekarang = self.kepala
        posisi = 0
        while sekarang is not None:
            if posisi == indeks:
                return sekarang.nilai
            sekarang = sekarang.berikutnya
            posisi += 1
        return None

    def ke_list(self) -> list:
        """Mengonversi isi senarai ke list Python untuk keperluan verifikasi."""
        hasil = []
        sekarang = self.kepala
        while sekarang is not None:
            hasil.append(sekarang.nilai)
            sekarang = sekarang.berikutnya
        return hasil

    def tampilkan(self) -> str:
        """Menampilkan isi senarai dalam format panah dan mengembalikan string-nya."""
        elemen = [str(x) for x in self.ke_list()]
        teks = " -> ".join(elemen) + " -> None" if elemen else "Kosong (None)"
        print(teks)
        return teks


def uji_senarai_berantai() -> None:
    """Menguji seluruh operasi SenaraiBerantai (hasil vs harapan berdampingan)."""
    print("=== Pengujian Bagian B: Simpul & SenaraiBerantai ===")
    sb = SenaraiBerantai()

    # 1. Sisip di awal dan akhir
    sb.sisip_di_awal(20)
    sb.sisip_di_awal(10)
    sb.sisip_di_akhir(30)
    sb.sisip_di_akhir(40)
    sb.sisip_di_akhir(50)
    print(f"Isi awal senarai -> Hasil: {sb.ke_list()} | Harapan: [10, 20, 30, 40, 50]")
    print("Tampilkan: ", end="")
    sb.tampilkan()

    # 2. Cari dan ambil berdasarkan indeks
    print(f"\nCari 30          -> Hasil: {sb.cari(30)} | Harapan: True")
    print(f"Cari 99          -> Hasil: {sb.cari(99)} | Harapan: False")
    print(f"Ambil indeks 0   -> Hasil: {sb.ambil(0)} | Harapan: 10")
    print(f"Ambil indeks 2   -> Hasil: {sb.ambil(2)} | Harapan: 30")
    print(f"Ambil indeks -1  -> Hasil: {sb.ambil(-1)} | Harapan: None")
    print(f"Ambil indeks 10  -> Hasil: {sb.ambil(10)} | Harapan: None")

    # 3. Uji hapus: node pertama, tengah, terakhir, dan tidak ada
    print("\n--- Pengujian Operasi Hapus ---")
    status_awal = sb.hapus(10)
    print(f"Hapus node pertama (10) -> Status: {status_awal} (Harapan: True) | Hasil: {sb.ke_list()} | Harapan: [20, 30, 40, 50]")

    status_tengah = sb.hapus(30)
    print(f"Hapus node tengah (30)  -> Status: {status_tengah} (Harapan: True) | Hasil: {sb.ke_list()} | Harapan: [20, 40, 50]")

    status_akhir = sb.hapus(50)
    print(f"Hapus node akhir (50)   -> Status: {status_akhir} (Harapan: True) | Hasil: {sb.ke_list()} | Harapan: [20, 40]")

    status_hilang = sb.hapus(999)
    print(f"Hapus nilai tidak ada (999) -> Status: {status_hilang} (Harapan: False) | Hasil: {sb.ke_list()} | Harapan: [20, 40]")


if __name__ == "__main__":
    uji_senarai_berantai()
