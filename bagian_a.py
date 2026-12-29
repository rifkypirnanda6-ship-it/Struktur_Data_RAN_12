"""
Bagian A — Merge Sort dan Quick Sort (30%)
Dikerjakan oleh: Rifky Pirnanda (2603061012)
"""

import random
import statistics
import time


def _gabung(kiri: list, kanan: list) -> list:
    """Menggabungkan dua list terurut menjadi satu list terurut."""
    hasil = []
    i = 0
    j = 0
    while i < len(kiri) and j < len(kanan):
        if kiri[i] <= kanan[j]:
            hasil.append(kiri[i])
            i += 1
        else:
            hasil.append(kanan[j])
            j += 1

    hasil.extend(kiri[i:])
    hasil.extend(kanan[j:])
    return hasil


def merge_sort(data: list) -> list:
    """Mengurutkan list secara rekursif menggunakan algoritma Merge Sort."""
    if len(data) <= 1:
        return list(data)

    tengah = len(data) // 2
    kiri = merge_sort(data[:tengah])
    kanan = merge_sort(data[tengah:])
    return _gabung(kiri, kanan)


def quick_sort(data: list) -> list:
    """Mengurutkan list secara rekursif menggunakan Quick Sort (pivot elemen tengah)."""
    if len(data) <= 1:
        return list(data)

    pivot = data[len(data) // 2]
    kiri = [x for x in data if x < pivot]
    tengah = [x for x in data if x == pivot]
    kanan = [x for x in data if x > pivot]
    return quick_sort(kiri) + tengah + quick_sort(kanan)


def insertion_sort(data: list) -> list:
    """Mengurutkan salinan list menggunakan algoritma Insertion Sort."""
    hasil = list(data)
    for i in range(1, len(hasil)):
        kunci = hasil[i]
        j = i - 1
        while j >= 0 and hasil[j] > kunci:
            hasil[j + 1] = hasil[j]
            j -= 1
        hasil[j + 1] = kunci
    return hasil


def uji_pengurutan() -> None:
    """Menampilkan pengujian hasil vs harapan secara berdampingan."""
    kasus_uji = [
        ("Data modul", [38, 27, 43, 3, 9, 82, 10, 15]),
        ("List kosong", []),
        ("Satu elemen", [42]),
        ("Sudah terurut", [1, 2, 3, 4, 5]),
        ("Terbalik", [5, 4, 3, 2, 1]),
        ("Dengan duplikat", [7, 2, 7, 1, 2, 9]),
    ]

    print("=== Pengujian Bagian A: Merge Sort & Quick Sort ===")
    for nama_kasus, data in kasus_uji:
        harapan = sorted(data)
        hasil_merge = merge_sort(data)
        hasil_quick = quick_sort(data)
        hasil_insertion = insertion_sort(data)
        print(f"\nKasus: {nama_kasus} | Input: {data}")
        print(f"  Merge Sort     -> Hasil: {hasil_merge} | Harapan: {harapan} | Cocok: {hasil_merge == harapan}")
        print(f"  Quick Sort     -> Hasil: {hasil_quick} | Harapan: {harapan} | Cocok: {hasil_quick == harapan}")
        print(f"  Insertion Sort -> Hasil: {hasil_insertion} | Harapan: {harapan} | Cocok: {hasil_insertion == harapan}")


def ukur_waktu(seed: int = 42) -> dict:
    """
    Mengukur waktu merge_sort, quick_sort, dan insertion_sort pada data acak
    n = 1.000, 2.000, 4.000, dan 8.000 sebanyak 5 rangkaian, lalu mengambil median.
    """
    ukuran_list = [1000, 2000, 4000, 8000]
    ulangan = 5
    rng = random.Random(seed)

    algoritma = {
        "Merge Sort": merge_sort,
        "Quick Sort": quick_sort,
        "Insertion Sort": insertion_sort,
    }
    catatan_waktu = {nama: {n: [] for n in ukuran_list} for nama in algoritma}

    for _ in range(ulangan):
        for n in ukuran_list:
            data_acak = [rng.randint(1, 100000) for _ in range(n)]
            for nama, fungsi in algoritma.items():
                mulai = time.perf_counter()
                fungsi(data_acak)
                selesai = time.perf_counter()
                catatan_waktu[nama][n].append((selesai - mulai) * 1000.0)  # ms

    median_waktu = {
        nama: {n: statistics.median(catatan_waktu[nama][n]) for n in ukuran_list}
        for nama in algoritma
    }

    print("\n=== Benchmark Bagian A (Median dari 5 Rangkaian, dalam milidetik) ===")
    header = f"{'n':>7} | {'Merge Sort (ms)':>16} | {'Quick Sort (ms)':>16} | {'Insertion Sort (ms)':>20} | {'Ins/Merge':>10} | {'Ins/Quick':>10}"
    print(header)
    print("-" * len(header))
    for n in ukuran_list:
        t_merge = median_waktu["Merge Sort"][n]
        t_quick = median_waktu["Quick Sort"][n]
        t_ins = median_waktu["Insertion Sort"][n]
        r_merge = t_ins / t_merge if t_merge > 0 else 0.0
        r_quick = t_ins / t_quick if t_quick > 0 else 0.0
        print(
            f"{n:>7} | {t_merge:>16.3f} | {t_quick:>16.3f} | {t_ins:>20.3f} | {r_merge:>9.2f}x | {r_quick:>9.2f}x"
        )

    print("\nRasio Pertumbuhan T(2n) / T(n):")
    for nama in algoritma:
        rasio_str = []
        for i in range(1, len(ukuran_list)):
            n_prev, n_curr = ukuran_list[i - 1], ukuran_list[i]
            t_prev = median_waktu[nama][n_prev]
            t_curr = median_waktu[nama][n_curr]
            rasio = t_curr / t_prev if t_prev > 0 else 0.0
            rasio_str.append(f"{n_curr}/{n_prev}={rasio:.2f}x")
        print(f"  {nama:<15}: " + ", ".join(rasio_str))

    return median_waktu


if __name__ == "__main__":
    uji_pengurutan()
    ukur_waktu()
