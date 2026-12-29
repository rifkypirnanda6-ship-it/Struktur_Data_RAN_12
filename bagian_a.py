"""
Bagian A — Merge Sort dan Quick Sort (30%)
Dikerjakan oleh: Rifky Pirnanda (2603061012)
"""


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


if __name__ == "__main__":
    uji_pengurutan()
