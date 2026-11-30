# Kamus Dataset TapClinic (HCI 2026)

Referensi kolom dataset untuk bab metode dan audit data sebelum analisis.
Sumber angka nyata: `study/data/real_2026-11.csv` (6 partisipan, direkam 25-26 November 2026).
Sumber skema: `prototype/js/telemetry.js` (`CSV_COLUMNS`), `prototype/js/experiment.js` (`buildSessionRecord`), `prototype/js/variant-a.js`, `prototype/js/variant-b.js`, `study/cloud-sync/google-apps-script.gs` (`DATASET_COLUMNS`).

---

## 1. Identitas dan kovariat

| Kolom | Tipe | Sumber | Diisi oleh | Definisi | Catatan |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `participant_id` | teks | manual | moderator | ID anonim partisipan | Prefilled dari `?pid=` atau urutan P01.. tapi kolomnya editable. Di data nyata muncul `P01 ` (spasi ikut tersimpan) dan campuran P01-P03 dengan P-HDGP/P-5A9C/P-UJR4 |
| `order` | `AB` / `BA` | manual dropdown | moderator | AB = Teks lalu TapClinic, BA = kebalikannya | Target seimbang. Data nyata 3 AB, 3 BA |
| `age` | int | manual | partisipan | Usia dalam tahun | Minimal 17, divalidasi di `experiment.js` |
| `gender` | `P` / `L` | manual | partisipan | Perempuan / Laki-laki | |
| `clinic_history` | `Pernah` / `Belum` | manual | partisipan | Riwayat kunjungan klinik kampus | |
| `hl_1`, `hl_2`, `hl_3` | int 1-4 | manual | partisipan | Cek literasi kesehatan 3 butir: memahami penjelasan dokter, menemukan info gejala, menilai kapan ke klinik. Skala 1 = sangat sulit s.d. 4 = sangat mudah | Diadaptasi dari 3 butir HLS-GER 2 via Albrink dkk. (2024), bukan HLS-EU-Q16 penuh |
| `hl_mean` | float 2 desimal | turunan | kode | `round((hl_1 + hl_2 + hl_3) / 3, 2)` | Dihitung di `buildSessionRecord`, bukan input manual |

Catatan kovariat: 5 dari 6 partisipan menjawab 3 pada ketiga butir. Mean sampel 3,06 ± 0,33, range efektif 1 poin. Tidak layak untuk uji korelasi atau regresi terhadap SUS.

---

## 2. Metrik Varian A (formulir teks bertahap)

| Kolom | Tipe | Sumber | Definisi | Catatan |
| :--- | :--- | :--- | :--- | :--- |
| `scenario_a` | `X` / `Y` | turunan | Kartu skenario yang dipakai di Varian A, mengikuti `order` | |
| `time_a_sec` | float 0,1 detik | telemetri | `performance.now()` dari antarmuka tugas muncul sampai submit final, minimum 0,1 | Wall-clock. Jeda mikir, baca kartu skenario, dan interaksi dengan moderator ikut terhitung. P01 351,7 detik adalah artefak jeda panjang, bukan kecepatan mengetik |
| `errors_a` | int | telemetri | `validation_error` (submit dengan kolom wajib kosong atau pain scale bukan bilangan bulat 1-10) + `back_step` (klik mundur ke langkah sebelumnya) | `study/protocol.md:32` juga mencantumkan `floor(backspaces / 5)`, tetapi kode belum menerapkannya. Selisih definisi ini wajib dilaporkan di makalah |
| `keystrokes_a` | int | telemetri | Setiap `insert*` dan setiap `delete*` dihitung satu | Total penekanan, bukan jumlah karakter final. Ada jalur `insertCompositionText` untuk Gboard Android |
| `backspaces_a` | int | telemetri | Subset `keystrokes_a` yang berupa delete | |

---

## 3. Metrik Varian B (TapClinic, peta tubuh)

| Kolom | Tipe | Sumber | Definisi | Catatan |
| :--- | :--- | :--- | :--- | :--- |
| `scenario_b` | `X` / `Y` | turunan | Kartu skenario yang dipakai di Varian B | Selalu kebalikan `scenario_a` |
| `time_b_sec` | float 0,1 detik | telemetri | Sama seperti A, dihitung `TaskTracker` | |
| `errors_b` | int | telemetri | `mis_tap` (tap di luar siluet), `cancel_region` (batal tanpa simpan), `finish_empty` (submit tanpa titik nyeri) | |
| `interactions_b` | int | telemetri | Jumlah event yang dilog: `tap_region`, `save_region`, `switch_view`, `step_next` | |
| `regions_b_count` | int | telemetri | Jumlah kunci di `entries`, yaitu jumlah area tubuh yang ditandai | Jumlah area, bukan jumlah titik tap |
| `vb_points_json` | JSON array | telemetri | Satu objek per keluhan: `regionId`, `x`, `y`, `distFromCentroid`, `inputMode`, `sensation`, `intensity`, `duration` | `x`/`y` adalah koordinat tap presisi di ruang SVG, bukan centroid zona. `inputMode` bernilai `keyboard` dan koordinat `null` bila partisipan memakai Enter/Space |

---

## 4. Instrumen dan penutup

| Kolom | Tipe | Sumber | Definisi | Catatan |
| :--- | :--- | :--- | :--- | :--- |
| `sus_a`, `sus_b` | float 0-100 | turunan | Rumus Brooke dari 10 butir Likert 1-5: `sum(ganjil: item-1, genap: 5-item) × 2,5` | Di data November 2026 jawaban mentah belum tersimpan, jadi skor P01 yang 100 tidak bisa diaudit. Sesi setelah revisi menyimpan `sus_a_items` dan `sus_b_items` |
| `sus_a_items`, `sus_b_items` | 10 angka dipisah `;` | telemetri | Jawaban Likert 1-5 tiap butir, urut butir 1 sampai 10 | Ditambahkan untuk audit skor. Hitung ulang dengan rumus Brooke dan bandingkan dengan `sus_a`/`sus_b` |
| `preference` | `A` / `B` / `Equal` | manual | partisipan | Diisi setelah sesi kedua | Data nyata: B 5/6, Equal 1/6 |
| `feedback` | teks bebas | manual | partisipan | Komentar kualitatif | Ikut masuk sheet, jadi hati-hati jika sheet dibagikan |
| `completed_at` | ISO 8601 UTC | kode | `new Date().toISOString()` saat sesi disimpan | UTC, jadi 7 jam di belakang WIB |

---

## 5. Di mana isi jawaban disimpan

Sejak revisi, seluruh kolom hasil `buildSessionRecord` sampai ke spreadsheet:

| Kolom | Tab tujuan | Isi |
| :--- | :--- | :--- |
| `va_lokasi_ketik`, `va_gejala_ketik`, `va_skala_nyeri` | `Detail_Respon_Pasien` | Teks yang diketik partisipan di Varian A |
| `vb_ringkasan_tap` | `Detail_Respon_Pasien` | Ringkasan teks: area, koordinat, sensasi, intensitas, durasi |
| `vb_region_ids` | `Detail_Respon_Pasien` | Daftar `regionId` yang disentuh |
| `vb_points_json` | `Detail_Respon_Pasien` | Koordinat tap presisi dan atribut tiap keluhan |
| `sus_a_items`, `sus_b_items` | `Dataset_Paper` | Jawaban mentah 10 butir SUS |

Catatan untuk data lama (November 2026): baris yang sudah ada hanya punya 24 kolom, jadi `vb_*` dan jawaban SUS mentah tidak tersedia untuk 6 partisipan pertama. Jangan mengarang nilai pengganti.

---

## 6. Hasil analisis N=6

Dihasilkan `study/analysis/analyze_usability.py` pada `real_2026-11.csv`. Selisih = B - A.

| Metrik | A (Teks) | B (TapClinic) | Selisih | Uji berpasangan |
| :--- | :--- | :--- | :--- | :--- |
| Waktu pengisian (detik) | 98,95 ± 127,71; median 45,20 (IQR 66,80) | 39,53 ± 19,88; median 37,00 (IQR 25,28) | -59,42 ± 122,64 | t(5) = -1,187, p = 0,2887, d_z = -0,48; Wilcoxon W = 7,0, p = 0,5625 |
| Jumlah error | 2,50 ± 5,21; median 0,00 (IQR 1,50) | 1,50 ± 1,52; median 1,50 (IQR 1,75) | -1,00 ± 5,14 | t(5) = -0,477, p = 0,6537, d_z = -0,19; Wilcoxon W = 3,0 (n=3), p = 1,0000 |
| Skor SUS (0-100) | 62,08 ± 19,39; median 53,75 | 69,58 ± 20,88; median 63,75 | +7,50 ± 14,05 | t(5) = 1,307, p = 0,2480, d_z = 0,53; Wilcoxon W = 0,0 (n=2), p = 0,5000 |
| Preferensi | Equal 1/6 | B 5/6 (83,3%) | | |

Interpretasi yang boleh ditulis: arah efek konsisten mendukung B pada waktu dan SUS, tetapi dengan N=6 tidak satu pun mencapai signifikansi. Varians waktu A didominasi P01 (351,7 detik).

Sebelum menulis bab hasil, putuskan dan dokumentasikan: P01 disertakan atau dikeluarkan. Kalau dikeluarkan, laporkan analisis sensitivitas berdampingan, jangan sembunyikan.

---

## 7. Larangan

- Jangan menyalin angka dari `study/data/sample_pilot_data.csv`. File itu sintetis (PILOT01-PILOT10) untuk menguji skrip. Rujukan: `README.md:78`, `CONTRIBUTING.md:36`, `paper/README.md:19`.
- Jangan menulis klaim signifikan dari dataset N=6.
- Jangan menyebut korelasi literasi kesehatan vs SUS, sampelnya homogen.
- Jangan menulis PIN atau token apa pun ke dokumen, commit, atau log.

---

## 8. Format angka

Export Google Sheets dengan locale Indonesia memakai koma desimal (`"351,7"`, `"2,67"`). `analyze_usability.py` sekarang menangani ini di `load_rows` lewat `parse_number`, termasuk format ribuan `1.234,5` dan `1,234.5`, serta memberi pesan error yang menyebut nama kolom dan nomor baris. Tidak perlu membersihkan CSV manual lagi. Uji regresinya ada di `study/analysis/test_analyze_usability.py`.