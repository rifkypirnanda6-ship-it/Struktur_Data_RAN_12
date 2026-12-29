"""
Bagian B — Linked List (35%)
Dikerjakan oleh: Aprilinusdi Aril (2603061013)
"""

import time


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


def bandingkan_performa() -> dict:
    """
    Membandingkan SenaraiBerantai vs list Python pada dua operasi:
    1. Sisip di awal 10.000 kali.
    2. Akses indeks tengah (5.000) sebanyak 1.000 kali pada data 10.000 elemen.
    """
    jumlah_elemen = 10000
    jumlah_akses = 1000
    indeks_tengah = jumlah_elemen // 2

    # Operasi 1: Sisip di awal 10.000 kali
    sb = SenaraiBerantai()
    mulai = time.perf_counter()
    for i in range(jumlah_elemen):
        sb.sisip_di_awal(i)
    waktu_sb_sisip = (time.perf_counter() - mulai) * 1000.0

    py_list = []
    mulai = time.perf_counter()
    for i in range(jumlah_elemen):
        py_list.insert(0, i)
    waktu_list_sisip = (time.perf_counter() - mulai) * 1000.0

    # Operasi 2: Akses indeks tengah 1.000 kali pada data 10.000 elemen
    mulai = time.perf_counter()
    for _ in range(jumlah_akses):
        _ = sb.ambil(indeks_tengah)
    waktu_sb_akses = (time.perf_counter() - mulai) * 1000.0

    mulai = time.perf_counter()
    for _ in range(jumlah_akses):
        _ = py_list[indeks_tengah]
    waktu_list_akses = (time.perf_counter() - mulai) * 1000.0

    print("\n=== Benchmark Bagian B: SenaraiBerantai vs list Python ===")
    print(f"{'Operasi':<42} | {'SenaraiBerantai (ms)':>20} | {'list Python (ms)':>18}")
    print("-" * 86)
    print(f"{'Sisip di awal (10.000 kali)':<42} | {waktu_sb_sisip:>20.3f} | {waktu_list_sisip:>18.3f}")
    print(f"{'Akses indeks tengah (1.000 kali)':<42} | {waktu_sb_akses:>20.3f} | {waktu_list_akses:>18.3f}")

    return {
        "sb_sisip_ms": waktu_sb_sisip,
        "list_sisip_ms": waktu_list_sisip,
        "sb_akses_ms": waktu_sb_akses,
        "list_akses_ms": waktu_list_akses,
    }


if __name__ == "__main__":
    uji_senarai_berantai()
    bandingkan_performa()
