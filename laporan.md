# Laporan Praktikum Tugas 4 — STI104 Struktur Data

**Topik:** Sorting Rekursif, Linked List, dan Hash Table  
**Repositori:** https://github.com/rifkypirnanda6-ship-it/Struktur_Data_RAN_12

## Pembagian Kerja Kelompok

| Bagian Tugas | Bobot | Anggota Kelompok | NIM | Berkas Terkait |
|---|---|---|---|---|
| Bagian A — Merge Sort dan Quick Sort | 30% | Rifky Pirnanda | 2603061012 | `bagian_a.py`, `gambar/pohon_merge_sort.svg`, `gambar/pohon_quick_sort.svg` |
| Bagian B — Linked List | 35% | Aprilinusdi Aril | 2603061013 | `bagian_b.py` |
| Bagian C — Hash Table | 35% | Novisen Sukmawati | 2603061011 | `bagian_c.py` |

Seluruh pengujian dan pengukuran dapat dijalankan sekaligus melalui `python main.py` atau per berkas (`python bagian_a.py`, `python bagian_b.py`, `python bagian_c.py`).

---

## Bab 1: Bagian A — Merge Sort dan Quick Sort (Rifky Pirnanda — 2603061012)

### 1.1 Implementasi Rekursif
- **Merge Sort (`merge_sort`)**: Membagi *list* menjadi dua bagian sama besar (`tengah = len(data) // 2`) secara rekursif hingga tersisa 0 atau 1 elemen, lalu menggabungkan kedua sub-list terurut menggunakan fungsi bantu `_gabung(kiri, kanan)`.
- **Quick Sort (`quick_sort`)**: Memilih elemen tengah `pivot = data[len(data) // 2]` (sesuai Modul 11 §C.4), mempartisi elemen menjadi tiga bagian (`< pivot`, `== pivot`, `> pivot`), lalu mengurutkan bagian kiri dan kanan secara rekursif.

### 1.2 Pohon Rekursi untuk `[38, 27, 43, 3, 9, 82, 10, 15]`

#### Pohon Rekursi Merge Sort
![Pohon Rekursi Merge Sort](gambar/pohon_merge_sort.svg)

#### Pohon Rekursi Quick Sort (Pivot Elemen Tengah)
![Pohon Rekursi Quick Sort](gambar/pohon_quick_sort.svg)

**Analisis Ketidakseimbangan Pohon Quick Sort:**  
Pohon rekursi *quick sort* di atas **tidak seimbang (miring)** hingga kedalaman 5 level (sedangkan *merge sort* seimbang di kedalaman 3 level). Penyebabnya adalah strategi pemilihan pivot `data[len(data) // 2]` hanya mengambil elemen pada **indeks tengah posisi array**, bukan **median nilai** dari data tersebut. Pada data `[38, 27, 43, 3, 9, 82, 10, 15]`, posisi tengah berulang kali kebetulan berisi nilai ekstrem:
1. Level 0 (`len=8`, indeks 4): pivot = `9` (nilai terkecil ke-2) $\rightarrow$ partisi kiri hanya `[3]`, partisi kanan menampung 6 elemen.
2. Level 1 (`len=6`, indeks 3): pivot = `82` (nilai terbesar) $\rightarrow$ partisi kanan kosong `[]`, partisi kiri menampung 5 elemen.
3. Level 2 (`len=5`, indeks 2): pivot = `43` (nilai terbesar di sub-array) $\rightarrow$ partisi kanan kosong `[]`, partisi kiri menampung 4 elemen.
4. Level 3 (`len=4`, indeks 2): pivot = `10` (nilai terkecil di sub-array) $\rightarrow$ partisi kiri kosong `[]`, partisi kanan menampung 3 elemen.

Akibatnya, ukuran masalah hampir tidak berkurang setengahnya pada setiap pemanggilan rekursif.

### 1.3 Pengukuran Waktu Eksekusi dan Rasio Pertumbuhan
Pengukuran dilakukan menggunakan `time.perf_counter()` pada data acak berukuran $n = 1.000, 2.000, 4.000,$ dan $8.000$ secara berurutan, diulang sebanyak 5 rangkaian, lalu diambil **nilai tengah (median)** tiap ukuran:

| $n$ | Merge Sort (ms) | Quick Sort (ms) | Insertion Sort (ms) | Rasio Insertion / Merge | Rasio Insertion / Quick |
|---:|---:|---:|---:|---:|---:|
| 1.000 | 2,472 | 1,998 | 31,299 | 12,66x | 15,67x |
| 2.000 | 5,676 | 5,015 | 131,471 | 23,16x | 26,21x |
| 4.000 | 13,522 | 11,488 | 513,544 | 37,98x | 44,70x |
| 8.000 | 33,048 | 24,381 | 2.210,997 | 66,90x | 90,68x |

**Rasio pertumbuhan $T(2n) / T(n)$:**
- **Merge Sort:** `2000/1000 = 2,30x`, `4000/2000 = 2,38x`, `8000/4000 = 2,44x`
- **Quick Sort:** `2000/1000 = 2,51x`, `4000/2000 = 2,29x`, `8000/4000 = 2,12x`
- **Insertion Sort:** `2000/1000 = 4,20x`, `4000/2000 = 3,91x`, `8000/4000 = 4,31x`

**Mengapa jarak antara Insertion Sort dan kedua algoritma rekursif makin lebar?**  
Dari rasio pertumbuhan terlihat bahwa setiap ukuran $n$ digandakan ($2\times$), waktu *merge sort* dan *quick sort* hanya naik sekitar **2,1x–2,5x** karena kompleksitas rata-ratanya $O(n \log n)$. Sebaliknya, waktu *insertion sort* melonjak sekitar **4x** lipat (3,91x–4,31x) setiap $n$ digandakan karena kompleksitasnya kuadratik $O(n^2)$ pada data acak. Perbedaan laju pertumbuhan ini membuat rasio keunggulan *quick sort* dan *merge sort* terhadap *insertion sort* terus melebar dari sekitar **12,7x–15,7x** pada $n=1.000$ menjadi **66,9x–90,7x** pada $n=8.000$.

---

## Bab 2: Bagian B — Linked List (Aprilinusdi Aril — 2603061013)

### 2.1 Implementasi dan Pengujian `Simpul` dan `SenaraiBerantai`
Kelas `Simpul` menyimpan atribut `nilai` dan `berikutnya`, sedangkan `SenaraiBerantai` mengelola pointer `kepala` dengan operasi:
- `sisip_di_awal(nilai)` dan `sisip_di_akhir(nilai)`
- `hapus(nilai)` — diuji pada simpul pertama (`10`), simpul tengah (`30`), simpul terakhir (`50`), serta nilai yang tidak ada (`999`), seluruhnya menghasilkan keluaran sesuai harapan.
- `cari(nilai)` — mengembalikan `True` atau `False`.
- `ambil(indeks)` — mengembalikan nilai pada posisi `indeks`, atau `None` jika `indeks < 0` maupun `indeks >= panjang`.
- `tampilkan()` — mencetak elemen berantai dalam format `10 -> 20 -> ... -> None`.

### 2.2 Perbandingan Performa dengan `list` Python

| Operasi | `SenaraiBerantai` (ms) | `list` Python (ms) |
|---|---:|---:|
| Sisip di awal (10.000 kali) | 3,496 | 42,552 |
| Akses indeks tengah (1.000 kali pada 10.000 elemen) | 417,899 | 0,070 |

### 2.3 Penjelasan Berdasarkan Tata Letak Memori

```text
SenaraiBerantai (Non-Contiguous / Tersebar di Memori):
[kepala] ---> [10 | *] ---> [20 | *] ---> [30 | *] ---> ... ---> None
              (addr A)      (addr X)      (addr M)

list Python (Contiguous Array of References):
[ ptr_0 | ptr_1 | ptr_2 | ptr_3 | ... | ptr_9999 ]
  addr+0  addr+8  addr+16 addr+24 ...
```

1. **Mengapa `SenaraiBerantai` unggul pada sisip di awal ($O(1)$ vs $O(n)$):**  
   Pada *linked list*, setiap simpul berdiri sendiri di memori dan terhubung melalui pointer. Menyisipkan elemen baru di awal cukup membuat `Simpul` baru lalu mengarahkan `simpul_baru.berikutnya = self.kepala` dan memperbarui `self.kepala` dalam waktu konstan $O(1)$ tanpa menyentuh simpul lainnya. Sebaliknya, `list` Python menyimpan referensi elemen secara bersebelahan (*contiguous*). Memanggil `list.insert(0, x)` memaksa Python menggeser seluruh elemen yang sudah ada satu posisi ke kanan ($O(n)$ per sisip, total $O(n^2)$ untuk 10.000 sisip).
2. **Mengapa `SenaraiBerantai` kalah telak pada akses indeks tengah ($O(n)$ vs $O(1)$):**  
   Karena simpul *linked list* tersebar di alamat memori yang tidak berurutan, untuk mencapai indeks ke-5.000 program harus menelusuri pointer satu per satu dari `kepala` sebanyak 5.000 langkah ($O(n)$). Sebaliknya, `list` Python mendukung *random access* $O(1)$ karena lokasi elemen ke-$i$ dapat dihitung langsung menggunakan aritmetika alamat (`alamat_awal + i * ukuran_pointer`).

---

## Bab 3: Bagian C — Hash Table (Novisen Sukmawati — 2603061011)

### 3.1 Implementasi Hash Table dan Hash Function
Kelas `HashTable` diimplementasikan dengan penanganan *collision* secara **chaining** (setiap slot pada `self.tabel` berupa `list` yang menampung pasangan `(kunci, nilai)`), serta menyediakan operasi `simpan(kunci, nilai)`, `ambil(kunci)`, dan `hapus(kunci)`.  

*Hash function* buatan sendiri untuk kunci `string` menggunakan **polynomial rolling hash**:
$$h(k) = \left(\sum_{i=0}^{|k|-1} \text{ord}(k_i) \cdot 31^{|k|-1-i}\right) \bmod \text{kapasitas}$$
Fungsi ini mempertimbangkan nilai ASCII sekaligus **urutan posisi setiap karakter**, sehingga string yang mirip atau merupakan permutasi huruf tetap menghasilkan indeks yang tersebar merata.

### 3.2 Eksperimen Faktor Beban (1.000 Kunci String Acak, Tanpa Rehashing)
**Cara pembuatan kunci:**  
Sebanyak 1.000 kunci *string* acak unik sepanjang 8 huruf kecil (`a`–`z`) dibuat menggunakan `random.Random(42)` dengan `random.choices(string.ascii_lowercase, k=8)` dan dicegah duplikatnya memakai `set`.

Percobaan dilakukan dengan `rehashing=False` pada empat faktor beban ($\alpha = \text{jumlah data} / \text{kapasitas}$):

| Faktor Beban ($\alpha$) | Kapasitas Tabel | Slot Terisi | Jumlah Collision | Panjang Rantai Terpanjang | Rata-rata Perbandingan |
|---:|---:|---:|---:|---:|---:|
| 0,25 | 4.000 | 895 | 105 | 4 | 1,124 |
| 0,50 | 2.000 | 788 | 212 | 5 | 1,254 |
| 1,00 | 1.000 | 640 | 360 | 5 | 1,484 |
| 2,00 | 500 | 433 | 567 | 7 | 2,011 |

### 3.3 Hubungan Faktor Beban dengan Kecepatan Pencarian & Kapan Tabel Diperbesar
- **Hubungan faktor beban dan kecepatan pencarian:**  
  Pada *hash table* dengan *chaining*, kompleksitas waktu pencarian rata-rata adalah $O(1 + \alpha)$. Ketika $\alpha$ kecil ($0{,}25$), sebagian besar slot hanya berisi 0 atau 1 elemen sehingga rata-rata perbandingan mendekati $1$ (`1,124`). Saat $\alpha$ meningkat hingga $2{,}00$, jumlah *collision* melonjak menjadi `567`, rantai terpanjang mencapai `7`, dan rata-rata perbandingan naik menjadi `2,011` (mendekati nilai teoretis $1 + \alpha/2 = 2{,}0$). Semakin tinggi faktor beban, semakin panjang rantai yang harus ditelusuri secara linear pada setiap pencarian.
- **Kapan tabel perlu diperbesar (*rehashing*):**  
  Tabel sebaiknya diperbesar (umumnya menggandakan kapasitas menjadi $2\times$ lalu memetakan ulang seluruh entri) ketika faktor beban melewati ambang batas tertentu, lazimnya **$\alpha > 0{,}75$**. Pada batas tersebut, keseimbangan antara efisiensi penggunaan memori dan kecepatan pencarian $O(1)$ tetap terjaga sebelum rantai *chaining* tumbuh terlalu panjang.
