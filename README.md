# TapClinic: Tap-Where-It-Hurts

**Anamnesis pra-konsultasi tanpa papan ketik, lewat peta tubuh yang bisa disentuh.**

[![Live demo](https://img.shields.io/badge/demo-sqiftree.github.io%2FTapClinic-1d6ff2?style=flat-square)](https://sqiftree.github.io/TapClinic/) ![Tanpa build tool](https://img.shields.io/badge/HTML%2FCSS%2FJS-tanpa%20build-2f855a?style=flat-square) [![MIT license](https://img.shields.io/badge/license-MIT-2f855a?style=flat-square)](LICENSE)

TapClinic adalah prototipe riset Interaksi Manusia dan Komputer (IMK/HCI) dari Informatika, Universitas Sebelas Maret (2026). Pasien menunjuk bagian tubuh yang sakit pada peta anatomi depan dan belakang, memilih sensasi lewat ikon, mengatur intensitas dengan slider wajah, lalu menentukan durasi. Hasilnya berupa kartu ringkasan yang langsung terbaca dokter, tanpa satu pun kolom teks yang wajib diketik.

Proyek ini juga membawa prototipe itu ke uji kebergunaan: satu kelompok mengerjakan skenario yang sama dengan formulir teks bertahap (Varian A) dan dengan TapClinic (Varian B), lalu kedua hasilnya dibandingkan.

[Demo langsung](https://sqiftree.github.io/TapClinic/) · [Alur tiga langkah](#alur-pasien-tiga-ketukan) · [Protokol eksperimen](study/protocol.md) · [Arsitektur](docs/architecture.md) · [Draf makalah](paper/draft-paper.md)

![Beranda TapClinic](docs/screenshots/01-beranda.png)

## Kenapa formulir teks jadi masalah

Albrink dkk. (2024) menguji aplikasi anamnesis tablet di ruang tunggu praktik dokter umum Jerman (*N* = 397). Skor SUS rata-ratanya baik, 77,8, tetapi regresi linier menunjukkan penurunan yang konsisten pada tiga kelompok: usia lebih tinggi (β = -0,17 per tahun; p = 0,001), literasi kesehatan lebih rendah (β = 1,48; p = 0,01), dan penutur non-asli bahasa aplikasi (β = -5,39; p = 0,01).

Dua hal tidak diukur dalam studi itu: tidak ada kelompok pembanding, dan tidak ada waktu penyelesaian tugas. TapClinic dirancang untuk menutup keduanya, dengan antarmuka visual-pertama yang diuji *within-subjects* melawan formulir teks bertahap.

## Alur pasien: tiga ketukan

1. **Lokasi.** Peta anatomi utuh depan dan belakang dengan 37 zona aktif (22 depan, 15 belakang). Kepala dipecah menjadi sub-zona (dahi, mata, telinga, hidung, pipi, mulut dan dagu) supaya tap di mata tidak tercatat sebagai satu blok kepala. Pin nyeri jatuh di titik sentuh sebenarnya, bukan di pusat zona, dan sorotan warna dipotong `clipPath` agar tidak keluar garis tubuh.
2. **Sensasi.** Enam ikon beranimasi: berdenyut, panas/terbakar, perih/menusuk, pegal/tegang, kesemutan/kebas, mual/pusing. Tidak ada kata yang perlu dibaca untuk memilih.
3. **Keparahan dan durasi.** Slider 1 sampai 10 dengan wajah ekspresif ala Wong-Baker, ditambah empat pilihan durasi berbasis ikon. Keduanya wajib, jadi ringkasan tidak pernah kosong.

<table>
  <tr>
    <td width="33%" valign="top"><img src="docs/screenshots/02-peta-tubuh.png" alt="Peta tubuh depan dan belakang, satu titik ketukan di dada kiri dengan zona tersorot"></td>
    <td width="33%" valign="top"><img src="docs/screenshots/03-sensasi.png" alt="Enam pilihan sensasi nyeri berupa ikon"></td>
    <td width="33%" valign="top"><img src="docs/screenshots/04-skala-nyeri.png" alt="Slider intensitas nyeri 1 sampai 10 dengan wajah dinamis"></td>
  </tr>
  <tr>
    <td align="center"><sub>Ketuk zona di peta depan atau belakang</sub></td>
    <td align="center"><sub>Pilih sensasi lewat ikon</sub></td>
    <td align="center"><sub>Intensitas 1-10 dan durasi wajib diisi</sub></td>
  </tr>
</table>

Tombol `Aa` di kanan atas bersifat opsional dan default mati. Saat dinyalakan, label satu kata muncul di tiap zona untuk pengguna yang butuh bantuan membaca. Mode standarnya tetap visual murni.

## Yang dilihat dokter

Setelah pasien menekan **Kirim ke Ruang Dokter**, layar menerima satu baris antrean EMR: peta tubuh dengan penanda area nyeri beserta skornya, ringkasan cepat tiga detik (lokasi, karakter, durasi, intensitas), dan catatan telemetri sesi. Dokter tidak perlu membuka rekam medis terpisah atau menebak dari kalimat bebas.

<table>
  <tr>
    <td width="40%" valign="top"><img src="docs/screenshots/05-ringkasan.png" alt="Kartu ringkasan keluhan pasien"></td>
    <td width="52%" valign="top"><img src="docs/screenshots/06-emr-dokter.png" alt="Layar antrean EMR untuk dokter dengan peta tubuh dan ringkasan"></td>
  </tr>
  <tr>
    <td align="center"><sub>Ringkasan yang diperiksa pasien sebelum dikirim</sub></td>
    <td align="center"><sub>Antrean pra-konsultasi di layar klinik</sub></td>
  </tr>
</table>

## Pembanding: formulir teks tiga langkah

Varian A memakai pertanyaan satu per layar dengan kolom teks bebas. Pasien harus mengetik lokasi, sensasi, dan durasinya sendiri. Versi inilah yang dipakai sebagai baseline di eksperimen, bukan sebagai desain yang direkomendasikan.

<img src="docs/screenshots/07-varian-a.png" width="280" alt="Formulir teks Varian A">

## Data pilot sintetis

Repositori ini menyertakan `study/data/sample_pilot_data.csv` (PILOT01 sampai PILOT10) supaya skrip analisis bisa dijalankan tanpa menunggu data lapangan. Angka berikut keluar dari file itu, jadi bukan hasil studi sungguhan:

| Metrik | Varian A (teks) | Varian B (TapClinic) |
| :--- | ---: | ---: |
| Waktu pengisian (detik) | 66,55 ± 10,81 | **27,37 ± 3,47** |
| Error tugas | 2,90 ± 1,37 | **0,40 ± 0,52** |
| Skor SUS (0-100) | 62,50 ± 7,45 | **84,00 ± 3,76** |

Uji berpasangan pada data yang sama memberi *t*(9) = -16,68 untuk waktu dan 11,49 untuk SUS, keduanya p < 0,001. Perlakukan sebagai uji coba pipeline, bukan klaim kebergunaan.

```sh
python3 study/analysis/analyze_usability.py study/data/sample_pilot_data.csv
```

## Menjalankan prototipe

Tidak ada `node`, `npm`, atau langkah build. Cukup server statis dari root repositori:

```sh
python3 -m http.server 8000
```

Buka `http://localhost:8000/prototype/`, atau langsung https://sqiftree.github.io/TapClinic/ yang dideploy otomatis dari branch `main` lewat GitHub Pages.

Di layar desktop, prototipe tampil di dalam bingkai ponsel. Tombol di kanan atas bisa melepas bingkai itu kalau ingin melihat layout penuh; pilihan terakhir tersimpan di `localStorage`.

## Menjalankan eksperimen

1. Buka **Mode Eksperimen HCI (A/B + SUS)** di beranda prototipe.
2. Isi ID partisipan anonim (`P01`, `P02`, ...), data demografis singkat, dan skala literasi kesehatan tiga butir. Urutan kondisi (AB atau BA) diseimbangkan otomatis.
3. Partisipan mengerjakan Skenario X di varian pertama, mengisi SUS 10 butir, lalu Skenario Y di varian kedua, mengisi SUS dan preferensi.
4. Klik **Simpan ke Dataset**, lalu unduh CSV dari panel **Data Tersimpan**.

Instrumen lengkapnya ada di [`study/sus-instrument-id.md`](study/sus-instrument-id.md), skenario dan rubrik akurasi di [`study/scenarios.md`](study/scenarios.md), lembar persetujuan di [`study/informed-consent.md`](study/informed-consent.md).

## Struktur repositori

```text
TapClinic-IMKProject/
├── prototype/          # Aplikasi HTML/CSS/JS standalone
│   ├── index.html
│   ├── css/styles.css
│   └── js/             # icons, anatomy-svg, variant-a/b, telemetry, experiment, app
├── design/             # Aset dan tautan Figma
├── docs/               # Rasional desain, spesifikasi hitbox, arsitektur
├── paper/              # Draf makalah dan ringkasan literatur
├── study/              # Protokol, instrumen, data pilot, skrip analisis
└── docs/screenshots/   # Tangkapan layar yang dipakai README ini
```

## Dokumentasi

- [Rasional desain](docs/design-rationale.md): temuan Albrink dkk. (2024) yang dipetakan ke keputusan desain.
- [Spesifikasi zona dan hitbox](docs/anatomy-hitbox-spec.md): ID zona, konvensi kiri/kanan pasien, dan aturan hitbox.
- [Arsitektur](docs/architecture.md): modul JavaScript, state machine, dan skema CSV.
- [Protokol studi](study/protocol.md): desain *within-subjects* dengan urutan diseimbangkan.
- [Draf makalah](paper/draft-paper.md): templat penulisan dalam Bahasa Indonesia.

## Tim peneliti

| Nama | NIM | Program Studi |
| :--- | :--- | :--- |
| **Yashif Victoriawan** | `L0124124` | Informatika, Universitas Sebelas Maret |
| **Rafy Dhia Najmi Ilham** | `L0124140` | Informatika, Universitas Sebelas Maret |
| **Odyssey Wibi Pradana** | `L0124153` | Informatika, Universitas Sebelas Maret |

## Referensi

Albrink, K., Schröder, D., Joos, C., Müller, F., & Noack, E. M. (2024). Usability of an app for medical history taking in general practice from the patients' perspective: Cross-sectional study. *JMIR Human Factors*, 11, Article e47755. https://doi.org/10.2196/47755