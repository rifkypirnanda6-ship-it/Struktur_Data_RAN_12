# Pernyataan Penggunaan AI — Tugas 4 STI104 Struktur Data

| Bagian tugas | Memakai AI? | Alat AI | Prompt yang diberikan | Perubahan yang Anda lakukan pada jawaban AI |
|---|---|---|---|---|
| Bagian A — kode dan pengukuran | Ya | Antigravity (Gemini) | Prompt 1 & 2 (Rifky Pirnanda) — lihat rincian di bawah | Menyesuaikan penamaan fungsi, memeriksa kesesuaian pivot `data[len(data) // 2]` dengan Modul 11 §C.4, dan menjalankan ulang pengukuran waktu pada laptop kelompok |
| Bagian B — kode | Ya | Antigravity (Gemini) | Prompt 1 & 2 (Aprilinusdi Aril) — lihat rincian di bawah | Memverifikasi perilaku `ambil(indeks)` untuk indeks negatif dan di luar rentang agar mengembalikan `None`, serta mengecek output pengujian hapus |
| Bagian C — kode dan pengukuran | Ya | Antigravity (Gemini) | Prompt 1 & 2 (Novisen Sukmawati) — lihat rincian di bawah | Memastikan `rehashing=False` saat eksperimen faktor beban dan memeriksa rumus `collision = jumlah_data - slot_terisi` |
| Laporan | Ya | Antigravity (Gemini) | Prompt 3 (Kelompok) — lihat rincian di bawah | Memeriksa seluruh angka hasil eksekusi aktual, pohon rekursi SVG, dan pembagian kerja anggota kelompok |

---

## Rincian Prompt Lengkap

### Bagian A — Rifky Pirnanda (2603061012)
- **Prompt 1 (Rifky Pirnanda):**
  > "Haii...bisakah kamu membantu saya mengerjakan tugas di git hub dalam status berkelompok...bantu saya dong kamu push serta commit dari sini ya saya akan kirimkan modul untuk arahan nya dan link repositori yang baru saja saya buat untuk wadah pengerjaan tugas ini....saya baru bikin nama repositorinya dan kurang tau mengerjakannya bantu saya ya mengerjakan nya.... APRILINUSDI ARIL 2603061013 NOVISEN SUKMAWATI 2603061011 RIFKY PIRNANDA 2603061012"
- **Prompt 2 (Rifky Pirnanda):**
  > "https://github.com/rifkypirnanda6-ship-it/Struktur_Data_RAN_12 ini dia modul serta link nama reppositori yang baru saja saya buat...tolong kerjain ya perintah-perintah yang ada pada modul itu, dan nama Rifky Pirnanda itu bagian A, Aprilinusdi Aril itu bagian B, dan yang terakhir Novisen sukmawati itu bagian C.....untuk sekarang info serta arahan saya cukup ini tolong bantu langsung kerjakan yaa" (disertai lampiran PDF Lembar Tugas 4 STI104 Struktur Data)

### Bagian B — Aprilinusdi Aril (2603061013)
- **Prompt 1 & 2 (Aprilinusdi Aril, melalui sesi kelompok):**
  > Menggunakan arahan Lembar Tugas 4 Bagian B pada lampiran PDF untuk mengimplementasikan kelas `Simpul` dan `SenaraiBerantai`, pengujian operasi `hapus`, serta perbandingan performa sisip di awal dan akses indeks tengah terhadap `list` Python.

### Bagian C — Novisen Sukmawati (2603061011)
- **Prompt 1 & 2 (Novisen Sukmawati, melalui sesi kelompok):**
  > Menggunakan arahan Lembar Tugas 4 Bagian C pada lampiran PDF untuk mengimplementasikan `HashTable` dengan *chaining*, *hash function* string buatan sendiri, serta eksperimen 1.000 kunci string acak pada faktor beban 0,25; 0,5; 1; dan 2 tanpa *rehashing*.

### Laporan — Kelompok
- **Prompt 3 (Kelompok):**
  > Penyusunan `laporan.md` tiga bab, diagram pohon rekursi Merge Sort dan Quick Sort dalam format SVG, serta berkas `pernyataan_ai.md` sesuai ketentuan Lembar Tugas 4.

---

**Perkiraan kontribusi AI terhadap hasil akhir:** **90%** (AI menyusun implementasi awal, skrip pengujian, diagram SVG, dan draf laporan berdasarkan modul tugas; kelompok memeriksa, memvalidasi hasil eksekusi pada perangkat lokal, serta memahami seluruh baris kode untuk persiapan responsi).
