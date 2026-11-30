# Spesifikasi Anatomi & Zona Hitbox TapClinic

Dokumen ini mendefinisikan koordinat, penamaan ID, konvensi sisi anatomis, dan aturan penyesuaian bila aset SVG anatomi diperbarui dari Figma.

---

## 1. Prinsip Desain Visual Anatomi

- **Kanvas SVG**: `viewBox="18 10 284 660"` (dirender dari koordinat internal 320 x 680, dipangkas supaya siluet pas di layar ponsel).
- **Kliping Presisi (`<clipPath>`)**: Setiap zona sentuh dibungkus `<clipPath>` yang mengikuti kontur luar siluet, sehingga sorotan warna keparahan tidak keluar garis tubuh.
- **Pembeda Visual Depan vs. Belakang (Tanpa Teks)**:
  - **Depan (Anterior)**: kontur alis, hidung, bibir netral, leher sternokleidomastoid, klavikula, kontur dada & tulang rusuk, pusar, garis pinggul anterior, patela, ibu jari menghadap luar, ujung jari kaki ke depan.
  - **Belakang (Posterior)**: kontur belakang kepala, tengkuk (C7), skapula, alur tulang belakang, lekuk sakral, kontur gluteal, fosa poplitea, gastroknemius, tendon Achilles, tumit.

---

## 2. Konvensi Kiri / Kanan Anatomis

Penamaan ID memakai **perspektif pasien**, bukan sisi layar pengamat:
- **Tampak Depan**: `*_right` di kiri layar (`x < 160`), `*_left` di kanan layar (`x > 160`).
- **Tampak Belakang**: `*_left` di kiri layar, `*_right` di kanan layar.
- **Kepala mengikuti aturan yang sama.** `front_head_mata_kiri` berada di kanan layar.

---

## 3. Daftar Zona Regional (37 zona aktif, 2 kunci legacy)

Kepala tidak lagi satu kotak. Sejak revisi titik presisi, kepala dipecah menjadi sub-zona dengan `parentId`, supaya tap di mata, hidung, dan dagu tidak tercatat sebagai satu area yang sama.

### A. Tampak Depan (`side: "front"`, 22 zona)

| No | `regionId` | Label (Ringkasan Dokter) | Pusat Pin `(cx, cy)` | Induk |
| :---: | :--- | :--- | :---: | :--- |
| 1 | `front_head_dahi` | Dahi & Ubun-ubun | `(160, 16)` | `front_head` |
| 2 | `front_head_mata_kanan` | Mata Kanan | `(142, 41)` | `front_head` |
| 3 | `front_head_mata_kiri` | Mata Kiri | `(178, 41)` | `front_head` |
| 4 | `front_head_telinga_kanan` | Telinga Kanan | `(117, 49)` | `front_head` |
| 5 | `front_head_telinga_kiri` | Telinga Kiri | `(203, 49)` | `front_head` |
| 6 | `front_head_hidung` | Hidung | `(160, 60)` | `front_head` |
| 7 | `front_head_pipi_kanan` | Pipi Kanan | `(136, 60)` | `front_head` |
| 8 | `front_head_pipi_kiri` | Pipi Kiri | `(184, 60)` | `front_head` |
| 9 | `front_head_mulut_dagu` | Mulut & Dagu | `(160, 78)` | `front_head` |
| 10 | `front_neck` | Leher Depan & Tenggorokan | `(160, 108)` | |
| 11 | `front_upper_arm_right` | Bahu & Lengan Atas Kanan | `(86, 176)` | |
| 12 | `front_upper_arm_left` | Bahu & Lengan Atas Kiri | `(234, 176)` | |
| 13 | `front_forearm_hand_right` | Lengan Bawah & Tangan Kanan | `(54, 298)` | |
| 14 | `front_forearm_hand_left` | Lengan Bawah & Tangan Kiri | `(266, 298)` | |
| 15 | `front_chest_right` | Dada Kanan | `(132, 166)` | |
| 16 | `front_chest_left` | Dada Kiri | `(188, 166)` | |
| 17 | `front_abdomen_upper` | Perut Atas / Ulu Hati | `(160, 234)` | |
| 18 | `front_abdomen_lower` | Perut Bawah & Panggul | `(160, 304)` | |
| 19 | `front_thigh_right` | Paha & Lutut Kanan | `(126, 416)` | |
| 20 | `front_thigh_left` | Paha & Lutut Kiri | `(194, 416)` | |
| 21 | `front_lower_leg_foot_right` | Betis & Kaki Kanan | `(126, 560)` | |
| 22 | `front_lower_leg_foot_left` | Betis & Kaki Kiri | `(194, 560)` | |

### B. Tampak Belakang (`side: "back"`, 15 zona)

| No | `regionId` | Label (Ringkasan Dokter) | Pusat Pin `(cx, cy)` | Induk |
| :---: | :--- | :--- | :---: | :--- |
| 1 | `back_head_kranium` | Kranium (Belakang Kepala) | `(160, 26)` | `back_head` |
| 2 | `back_head_tengkuk_atas` | Tengkuk Atas | `(160, 70)` | `back_head` |
| 3 | `back_neck` | Tengkuk & Leher Belakang | `(160, 108)` | |
| 4 | `back_upper_arm_left` | Bahu & Lengan Atas Kiri (Belakang) | `(86, 176)` | |
| 5 | `back_upper_arm_right` | Bahu & Lengan Atas Kanan (Belakang) | `(234, 176)` | |
| 6 | `back_forearm_hand_left` | Lengan Bawah & Tangan Kiri (Belakang) | `(54, 298)` | |
| 7 | `back_forearm_hand_right` | Lengan Bawah & Tangan Kanan (Belakang) | `(266, 298)` | |
| 8 | `back_upper_back` | Punggung Atas & Belikat | `(160, 164)` | |
| 9 | `back_mid_back` | Punggung Tengah | `(160, 228)` | |
| 10 | `back_lower_back` | Pinggang & Punggung Bawah | `(160, 278)` | |
| 11 | `back_glutes` | Pinggul & Bokong | `(160, 332)` | |
| 12 | `back_thigh_left` | Paha Belakang & Lipatan Lutut Kiri | `(126, 418)` | |
| 13 | `back_thigh_right` | Paha Belakang & Lipatan Lutut Kanan | `(194, 418)` | |
| 14 | `back_lower_leg_foot_left` | Betis & Tumit Kiri | `(126, 560)` | |
| 15 | `back_lower_leg_foot_right` | Betis & Tumit Kanan | `(194, 560)` | |

### C. Kunci Legacy (tidak dirender)

| `regionId` | Status | Fungsi |
| :--- | :--- | :--- |
| `front_head` | `legacy: true` | Induk sub-zona depan, tetap ada agar data lama terbaca |
| `back_head` | `legacy: true` | Induk sub-zona belakang |

`getRegionsBySide()` melewatkan zona `legacy`, jadi UI hanya menampilkan 37 zona. `resolveParentRegion(id)` memetakan sub-zona ke induknya untuk analisis yang masih memakai `front_head` / `back_head`.

---

## 4. Titik Tap Presisi (bukan centroid zona)

Setiap entri keluhan menyimpan empat field koordinat selain `regionId`:

| Field | Arti | Sumber |
| :--- | :--- | :--- |
| `x`, `y` | Posisi jari dalam koordinat SVG | `getScreenCTM().inverse()` dari event klik, dibulatkan 1 desimal |
| `distFromCentroid` | Jarak Euclidean dari pusat zona | Dihitung saat tap; indikator zona terlalu kasar |
| `inputMode` | `pointer` atau `keyboard` | Navigasi Enter/Space tidak punya koordinat, jadi `x`/`y` bernilai `null` |

Aturan implementasi:

1. Jangan menghitung koordinat dengan rasio `getBoundingClientRect()` saja. SVG memakai `preserveAspectRatio` default, jadi ada letterboxing. Pakai `getScreenCTM()` yang sudah menangani letterboxing dan CSS transform.
2. Pin nyeri dirender di `entry.x`/`entry.y`, bukan `cx`/`cy` zona; ada cincin putus-putus penanda titik presisi.
3. Saat area dipilih tapi belum disimpan, pin pratinjau memakai `pendingPoint` supaya peneliti dan partisipan melihat titik yang sama.
4. Data lama tanpa koordinat tetap valid; pin jatuh kembali ke centroid zona.

---

## 5. Panduan Penyesuaian Saat Menerima Ekspor SVG dari Figma

1. Ekspor siluet tubuh luar sebagai satu `<path>` bersih, perbarui konstanta `FRONT_OUTLINE_PATH` dan `BACK_OUTLINE_PATH` di `prototype/js/anatomy-svg.js`.
2. Sesuaikan `viewBox` bila proporsi Figma berbeda, lalu perbarui SEMUA `cx`/`cy` di `ANATOMY_REGIONS` pada commit yang sama.
3. Jangan mengganti `regionId` yang sudah ada. Skenario di `study/scenarios.md` dan telemetri bergantung padanya. Kalau butuh zona baru, tambah dengan `parentId`, jangan menimpa.
4. Kalau menambah sub-zona kepala, pastikan seluruh kotak kepala tertutup tanpa celah, karena celah di dalam siluet akan terhitung `mis_tap` dan menggelembungkan `errors_b`.
5. Tampak samping belum ada. Kalau nanti ditambahkan, buat viewMode tunggal `side` dengan hidung menghadap satu arah tetap, dan jangan masukkan ke tampilan `dual` karena terlalu kecil di ponsel.