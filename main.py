"""
Program Utama Tugas 4 — STI104 Struktur Data
Kelompok:
- Bagian A (30%): Rifky Pirnanda (2603061012)
- Bagian B (35%): Aprilinusdi Aril (2603061013)
- Bagian C (35%): Novisen Sukmawati (2603061011)
"""

from bagian_a import uji_pengurutan, ukur_waktu
from bagian_b import uji_senarai_berantai, bandingkan_performa
from bagian_c import uji_hash_table, eksperimen_faktor_beban


def main() -> None:
    """Menjalankan seluruh pengujian dan pengukuran untuk Bagian A, B, dan C."""
    uji_pengurutan()
    ukur_waktu()
    print()
    uji_senarai_berantai()
    bandingkan_performa()
    print()
    uji_hash_table()
    eksperimen_faktor_beban()


if __name__ == "__main__":
    main()
