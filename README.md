# Cloudstream Extensions Repository

Katalog metadata dan tautan distribusi plugin Cloudstream. Daftar utama berada di `plugins.json`; klasifikasi konten yang dinormalisasi berada di `kategori.json`.

## Isi repository

| Berkas | Fungsi |
|---|---|
| `plugins.json` | Metadata plugin dan URL unduhan paket `.cs3`; provider dibatasi ke bahasa `id` dan `en`. |
| `list_provider.txt` | Daftar kontrol sederhana, satu provider per baris: `nomor/nama/kategori/language`. Kategori ganda dipisahkan koma. |
| `kategori.json` | Indeks kategori konten per URL; tidak mengubah metadata asli `tvTypes`. |
| `sumber.txt` | Daftar URL `repo.json` sumber plugin. |
| `hapus.txt` | Arsip plugin dengan URL unduhan terbukti mati (HTTP 404/410 setelah verifikasi). |
| `blokir-dewasa.json` | Daftar URL yang dikecualikan permanen karena metadata NSFW atau nama provider terindikasi konten dewasa. |
| `blokir-kualitas.json` | Daftar URL paket yang dikeluarkan karena gagal validasi statis; bukan arsip URL mati dan tidak dipulihkan otomatis. |
| `.github/workflows/audit-plugin-urls.yml` | Otomatisasi discovery, sinkronisasi, audit, dan pembaruan dokumentasi. |

## Kategori katalog
`kategori.json` mengikuti sepuluh kategori Cloudstream:
1. **Movie** — film.
2. **Series** — serial dan acara episodik.
3. **Anime** — anime, film anime, dan OVA.
4. **Cartoon** — kartun dan animasi.
5. **Asian Drama** — drama Asia.
6. **Livestream** — siaran langsung dan TV live.
7. **Documentary** — dokumenter.
8. **Torrent** — provider bertipe torrent.
9. **Audio** — audio dan musik.
10. **Others** — tipe lain atau metadata yang belum dikenal.

Pemetaan dilakukan dari `tvTypes` asli, termasuk variasi penulisan seperti `TvSeries`, `AnimeMovie`, dan `AsianDrama`. Nilai `tvTypes` di `plugins.json` tetap dipertahankan karena merupakan metadata sumber Cloudstream. `list_provider.txt` memakai kategori yang sama dan tetap menjadi sumber kontrol manual; kategori ganda dipisahkan koma. Nama dan bahasa diterapkan ke `plugins.json`, sedangkan kategori diterapkan ke `kategori.json` tanpa menimpa `tvTypes`. `provider_map.json` menyimpan pemetaan nomor permanen ke URL dan `internalName`; jangan edit file pemetaan ini secara manual. Nomor provider tidak digeser, dan provider baru mendapat nomor berikutnya. Baris yang dihapus dari `list_provider.txt` akan dikeluarkan dari katalog aktif. Tipe yang tidak dikenal atau tidak terklasifikasi dimasukkan ke **Others**.
## Kebijakan kualitas dan penghapusan

- Hanya HTTP 404/410 yang terkonfirmasi setelah percobaan ulang yang boleh dipindahkan ke `hapus.txt`.
- HTTP 401, 403, 429, timeout, kegagalan DNS, gangguan jaringan, dan respons yang belum pasti bukan bukti URL mati.
- Paket harus berupa ZIP valid, lolos CRC, memiliki tepat satu `manifest.json`, memenuhi field wajib, dan memuat DEX.
- Paket yang gagal validasi kompatibilitas statis dikeluarkan dari katalog dan dicatat di `blokir-kualitas.json` agar tidak diimpor ulang. Ini tidak menyatakan URL-nya mati.
- Peringatan metadata tidak otomatis menyebabkan penghapusan. Perbaikan metadata hanya dilakukan bila ada bukti dari paket atau sumber.
- Konflik `internalName` tidak otomatis dihapus karena bisa mewakili provider berbeda. Binary identik hanya dideduplikasi setelah hash diverifikasi.
- Konten NSFW dikeluarkan dari katalog dan dicatat terpisah di `blokir-dewasa.json`. Filter juga memeriksa nama provider (case-insensitive) terhadap keyword dewasa seperti porn/porno, bokep, hentai, xxx, erotic, adult, nsfw, jav, sex, nude, OnlyFans, dan situs dewasa terkait; URL yang terdeteksi diblokir permanen agar tidak masuk kembali dari sumber.
- Audit workflow bersifat statis; lulus pemeriksaan ZIP/manifest bukan bukti pengujian runtime di aplikasi Android Cloudstream.

## Otomatisasi

GitHub Actions dijadwalkan setiap hari pukul **03.00 WIB** (20.00 UTC) dan dapat dijalankan manual melalui `workflow_dispatch`.

Alur kerja:
1. Membaca dan memvalidasi `list_provider.txt` bersama `provider_map.json`; menerapkan nama/bahasa ke `plugins.json` dan kategori ke indeks kategori.
2. Menyaring provider agar hanya bahasa `id` dan `en` yang dipertahankan.
3. Menemukan repository sumber dengan istilah pencarian Inggris/Indonesia; sumber baru hanya diterima bila metadata plugin memuat bahasa `id` atau `en`.
4. Memfilter daftar blokir NSFW/kualitas serta mendeteksi keyword dewasa pada nama dan internalName provider sebelum audit maupun impor.
5. Memeriksa paket katalog; hanya 404/410 terkonfirmasi yang diarsipkan.
6. Memulihkan paket dari arsip jika kembali tersedia dan memenuhi aturan.
7. Mengimpor plugin baru berbahasa `id`/`en` yang lolos pemeriksaan dan tidak masuk daftar blokir.
8. Menjalankan quality gate ZIP, manifest, DEX, metadata, dan konflik provider.
9. Memperbarui kategori dari kontrol, menambahkan provider baru ke `list_provider.txt` dengan nomor permanen dan mencatat URL-nya di `provider_map.json`, lalu memperbarui README dan menyimpan perubahan ke `main`.

## Status otomatis

<!-- AUTO-SYNC-STATUS:START -->
## Sinkronisasi otomatis

- Terakhir dijalankan: **2026-12-30 08:19:03 WIB**
- Jadwal: setiap hari pukul **03.00 WIB**.
- Plugin aktif di katalog: **474**
- Repo sumber baru ditemukan: **0**
- Arsip plugin tidak aktif: **28**
- Dipindahkan ke hapus.txt: **13**
- Dipulihkan dari hapus.txt: **0**
- Plugin baru dari sumber: **4**
- Pemeriksaan tidak pasti (tidak dihapus/tidak ditambahkan): **1**
- Daftar sumber gagal dibaca: **12**

Aturan: hanya HTTP 404/410 setelah percobaan ulang yang dipindahkan ke arsip. Timeout, 403, 429, gangguan jaringan, dan respons ZIP tidak valid diperlakukan sebagai belum pasti. Paket baru harus lolos pemeriksaan unduhan dan ZIP. URL harus unik; plugin baru dengan internalName yang sudah ada dilewati. Konflik internalName lama dilaporkan, bukan dihapus otomatis.

Lihat [plugins.json](plugins.json), [hapus.txt](hapus.txt), [sumber.txt](sumber.txt), dan [workflow](.github/workflows/audit-plugin-urls.yml).
<!-- AUTO-SYNC-STATUS:END -->

<!-- AUTO-WORKFLOW-FINAL:START -->
## Status akhir workflow harian

- Pemeriksaan terakhir: **2026-12-30 08:19:11 WIB**
- Sinkronisasi katalog: **SUCCESS**
- Quality gate: **SUCCESS — ADA TEMUAN**
- Status keseluruhan: **PERLU PERHATIAN**
- [Detail GitHub Actions run #52653130711](https://github.com/ic-wan/cloudstream_repo/actions/runs/52653130711)
- [Indeks kategori setiap URL](kategori.json)

**Hasil pemeriksaan kualitas terakhir:**
- Paket diperiksa: **474**
- Lulus validasi statis: **472**
- Gagal validasi statis: **2**
- Peringatan metadata: **100**
- Perbaikan metadata: **23**
- Konflik provider: **5**
- Duplikat identik dibersihkan: **0**
- URL dikategorikan: **474**
- URL perlu tinjauan kategori: **3**
- Distribusi kategori: **Movie=222; Series=225; Anime=235; Cartoon=25; Asian Drama=107; Livestream=32; Documentary=5; Torrent=6; Audio=4; Others=42**

Catatan: pemeriksaan kompatibilitas yang dijalankan otomatis bersifat statis. Plugin belum dinyatakan teruji runtime di aplikasi Android Cloudstream.
<!-- AUTO-WORKFLOW-FINAL:END -->

## Batasan audit

Audit otomatis memeriksa integritas paket dan konsistensi metadata secara statis. Audit tidak menjalankan plugin di aplikasi Cloudstream, tidak menjamin layanan sumber selalu aktif, dan tidak membuktikan keamanan konten atau situs tujuan. Pengujian runtime tetap memerlukan perangkat Android dengan aplikasi Cloudstream.
