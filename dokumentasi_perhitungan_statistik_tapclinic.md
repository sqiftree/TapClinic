# Dokumentasi Perhitungan Statistik — TapClinic ($N = 21$)

Dokumen ini menjelaskan metodologi penyaringan data, rumus matematika, dan hasil perhitungan statistik untuk seluruh tabel pada naskah *TapClinic: Perancangan dan Evaluasi Kebergunaan Antarmuka Peta Tubuh Bebas Papan Ketik untuk Anamnesis Pra-Konsultasi*.

> **Catatan Privasi & Etika Data:** Berkas dataset mentah (`TapClinic HCI Dataset (2026).xlsx`) **tidak disertakan** di repositori publik ini karena memuat identitas awal dan teks keluhan pribadi partisipan. Seluruh angka di bawah ini direproduksi menggunakan skrip Python (`SciPy`) secara lokal dari dataset terdeidentifikasi.

---

## 1. Penyaringan Data (*Data Screening*)

Dari total **25 rekaman mentah** pada lembar `Dataset_Paper`:
* **3 baris dikeluarkan** karena merupakan uji teknis *deployment* sistem (berawalan `TEST_`).
* **1 baris dikeluarkan** karena berisi respons non-medis yang tidak relevan dengan tugas eksperimen.
* **Sampel final valid:** **$N = 21$ partisipan berpasangan** (direkode menjadi `R01`–`R21`), terdiri dari 6 partisipan Gelombang 1 (peta 28 zona) dan 15 partisipan Gelombang 2 (peta 37 zona dengan log butir SUS mentah dan koordinat SVG).

### Ringkasan Karakteristik Sampel (Tabel 2)

| Karakteristik | Nilai |
| :--- | :--- |
| Urutan AB / BA | 11 (52,38%) / 10 (47,62%) |
| Laki-laki / Perempuan | 16 (76,19%) / 5 (23,81%) |
| Usia 20–21 / 60 tahun | 18 (85,71%) / 3 (14,29%) |
| Usia, Rata-rata ($SD$); Median | 25,95 (14,25); 20 tahun |
| Pernah / Belum ke klinik | 13 (61,90%) / 8 (38,10%) |
| Skor cek literasi, Rata-rata ($SD$) | 3,02 (0,37); rentang 2,33–4,00 |
| Gelombang 1 / 2 | 6 / 15 |

---

## 2. Perhitungan Skor SUS & Reliabilitas Internal

Skor *System Usability Scale* (SUS) dihitung menggunakan persamaan standar Brooke (1996) pada skala Likert 1–5 untuk 10 butir pernyataan:

$$\mathrm{SUS} = 2{,}5 \left[ \sum_{i \in \{1,3,5,7,9\}} (x_i - 1) + \sum_{j \in \{2,4,6,8,10\}} (5 - x_j) \right]$$

* $x_i$: skor butir bernomor ganjil (pernyataan positif).
* $x_j$: skor butir bernomor genap (pernyataan negatif).
* Skor akhir berada pada rentang $0$–$100$ (bukan persentase).
* **Reliabilitas Internal (Cronbach's $\alpha$):** Dihitung pada subset Gelombang 2 ($n = 15$) yang memiliki log 10 butir mentah setelah pembalikan skor butir negatif:
  * Varian A: $\alpha_A = 0{,}854$
  * Varian B: $\alpha_B = 0{,}880$

---

## 3. Uji Normalitas & Hasil Komparatif Berpasangan (Tabel 3)

Uji normalitas **Shapiro–Wilk** terhadap selisih berpasangan ($B - A$) menunjukkan bahwa seluruh metrik **tidak berdistribusi normal**:
* Waktu: $p = 0{,}000062$
* Aksi input: $p = 0{,}000477$
* Galat: $p = 0{,}0000034$
* SUS: $p = 0{,}01866$

Oleh karena itu, pengujian hipotesis menggunakan uji non-parametrik **Wilcoxon Signed-Rank** dua sisi (pendekatan asimtotik tanpa koreksi kontinuitas, mengabaikan selisih nol, peringkat rata-rata untuk *ties*). Sebaran data dilaporkan melalui Rata-rata ($M$), Simpangan Baku sampel ($SD$, dengan pembagi $n - 1$), Median, dan *Interquartile Range* ($\mathrm{IQR} = Q_3 - Q_1$).

| Metrik | Varian A | Varian B | $W$ | $p$ (Nominal) |
| :--- | :---: | :---: | :---: | :---: |
| **Waktu (detik)**, $M$ ($SD$) | 83,25 (78,36) | 50,05 (35,99) | 51,0 | 0,0250 |
| Waktu, Median (IQR) | 58,50 (57,90) | 43,00 (43,20) | — | — |
| **Aksi input**, $M$ ($SD$)$^{*}$ | 73,43 (63,42) | 17,76 (12,62) | 1,0 | 0,000103 |
| Aksi input, Median (IQR) | 45,00 (61,00) | 13,00 (12,00) | — | — |
| **Galat**, $M$ ($SD$) | 0,90 (2,84) | 0,71 (1,27) | 21,0 | 0,8563 |
| Galat, Median (IQR) | 0,00 (0,00) | 0,00 (1,00) | — | — |
| **SUS**, $M$ ($SD$) | 64,05 (17,18) | 68,93 (18,53) | 20,5 | 0,0440 |
| SUS, Median (IQR) | 57,50 (15,00) | 62,50 (35,00) | — | — |

*\*Catatan: `keystrokes_a` pada Varian A sudah mencakup kejadian penghapusan (`backspaces_a`: $M = 12{,}38$, $SD = 16{,}18$, median $= 6$).*

---

## 4. Perubahan Rata-Rata, Ukuran Efek ($d_z$), dan Koreksi Holm (Tabel 4)

### Rumus yang Digunakan
1. **Selisih Rata-Rata:** $\Delta = M_B - M_A$
2. **Persentase Perubahan Relatif:**
   $$\text{Perubahan (\%)} = \frac{M_B - M_A}{M_A} \times 100\%$$
3. **Ukuran Efek Cohen's $d_z$ (untuk sampel berpasangan):**
   $$d_z = \frac{M_{B-A}}{SD_{B-A}}$$
   dengan $M_{B-A}$ adalah rata-rata selisih individual dan $SD_{B-A}$ adalah simpangan baku dari selisih individual.
4. **Koreksi Holm (*Step-Down*):** Mengurutkan 4 nilai $p$ nominal dari terkecil ke terbesar, lalu mengalikannya berturut-turut dengan $(4, 3, 2, 1)$ dengan batas atas $1{,}0$ dan menjaga sifat monotonik tidak menurun.

### Hasil Perhitungan

| Urutan $p$ | Metrik | $B - A$ | Perubahan | $d_z$ | $p$ Awal | Pengali | $p_{\mathrm{Holm}}$ |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| 1 | Aksi input | $-55{,}67$ | $-75{,}81\%$ | $-0{,}90$ | 0,000103 | $\times 4$ | **0,000412** |
| 2 | Waktu | $-33{,}20$ dtk | $-39{,}88\%$ | $-0{,}46$ | 0,024970 | $\times 3$ | 0,074910 |
| 3 | SUS | $+4{,}88$ poin | $+4{,}88$ | $+0{,}43$ | 0,044029 | $\times 2$ | 0,088058 |
| 4 | Galat | $-0{,}19$ | $-21{,}05\%$ | $-0{,}07$ | 0,856311 | $\times 1$ | 0,856311 |

---

## 5. Analisis Sensitivitas & Subkelompok (Tabel 5)

Analisis sensitivitas mengulang perhitungan rata-rata dan uji Wilcoxon (nilai $p$ nominal) setelah mengecualikan kasus ekstrem atau indikasi *straight-lining*:

| Analisis / Subkelompok | $n$ | Varian A | Varian B | Keterangan |
| :--- | :---: | :---: | :---: | :--- |
| Waktu tanpa *outlier* R01 (dtk) | 20 | 69,83 | 49,98 | $-28{,}43\%$; $p = 0{,}0438$ |
| SUS tanpa pola identik terverifikasi | 19 | 65,39 | 70,92 | $+5{,}53$; $p = 0{,}0388$ |
| SUS tanpa 4 kasus indikatif (*SUS = 50*) | 17 | 67,21 | 73,38 | $+6{,}18$; $p = 0{,}0388$ |
| Waktu usia 20–21 tahun (dtk) | 18 | 72,42 | 46,61 | $-35{,}64\%$ (deskriptif) |
| Waktu usia 60 tahun (dtk) | 3 | 148,23 | 70,70 | $-52{,}30\%$ (deskriptif) |
| Waktu Gelombang 1 (dtk) | 6 | 98,95 | 39,53 | $-60{,}05\%$ (deskriptif) |
| Waktu Gelombang 2 (dtk) | 15 | 76,97 | 54,26 | $-29{,}51\%$ (deskriptif) |
| Waktu urutan AB (dtk) | 11 | 72,88 | 52,25 | Deskriptif |
| Waktu urutan BA (dtk) | 10 | 94,66 | 47,63 | Deskriptif |

---

## 6. Preferensi Pengguna & Koordinat Titik Sentuh

* **Preferensi (Uji Binomial Dua Sisi, peluang $0{,}5$):**
  * Memilih Varian B: **18 / 21 (85,71%)**, Setara: 2 (9,52%), Varian A: 1 (4,76%).
  * Uji binomial B vs. bukan B (18 dari 21): $p = 0{,}00149$.
  * Uji binomial B vs. A tanpa pilihan setara (18 dari 19): $p = 0{,}0000763$.
* **Koordinat Titik Sentuh (Gelombang 2, $n = 15$, total 20 entri keluhan):**
  * Seluruh entri tercatat dengan mode `pointer`.
  * Jarak titik terhadap pusat zona (`distFromCentroid`): rata-rata **$17{,}89$ unit SVG** ($SD = 10{,}24$; median $16{,}20$; rentang $1{,}70$–$35{,}60$).
  * Sebanyak 5 dari 20 entri memanfaatkan sub-zona kepala (dahi, hidung, tengkuk atas) dengan jarak $2{,}8$–$16{,}7$ unit SVG.

---

## 7. Reproduksi Perhitungan

Untuk menjalankan ulang seluruh perhitungan secara lokal:
1. Tempatkan berkas dataset lokal (`TapClinic HCI Dataset (2026).xlsx`) pada direktori yang sama dengan `analyze_tapclinic.py` (pastikan berkas `.xlsx` masuk ke `.gitignore`).
2. Instal dependensi Python: `pip install pandas numpy scipy openpyxl`.
3. Jalankan skrip: `python analyze_tapclinic.py`.