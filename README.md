# Cloudstream Extensions Repository

Katalog metadata dan tautan distribusi plugin Cloudstream. Daftar utama berada di `plugins.json`; klasifikasi konten yang dinormalisasi berada di `kategori.json`.

## Isi repository

| Berkas | Fungsi |
|---|---|
| `plugins.json` | Metadata plugin dan URL unduhan paket `.cs3`; provider dibatasi ke bahasa `id` dan `en`. |
| `list_provider.json` | Daftar kontrol provider yang dapat diedit: nomor permanen, nama, kategori, bahasa, dan URL unik. Workflow menerapkannya sebelum proses sinkronisasi. |
| `kategori.json` | Indeks kategori konten per URL; tidak mengubah metadata asli `tvTypes`. |
| `sumber.txt` | Daftar URL `repo.json` sumber plugin. |
| `hapus.txt` | Arsip plugin dengan URL unduhan terbukti mati (HTTP 404/410 setelah verifikasi). |
| `blokir-dewasa.json` | Daftar URL yang dikecualikan permanen karena ditandai NSFW. |
| `blokir-kualitas.json` | Daftar URL paket yang dikeluarkan karena gagal validasi statis; bukan arsip URL mati dan tidak dipulihkan otomatis. |
| `.github/workflows/audit-plugin-urls.yml` | Otomatisasi discovery, sinkronisasi, audit, dan pembaruan dokumentasi. |

## Kategori katalog

`kategori.json` menggunakan enam kategori tetap:

1. **Anime & Donghua** — anime, film anime, dan OVA.
2. **Film & Serial** — film, serial TV, drama Asia, kartun, dan animasi non-anime.
3. **TV & Live** — siaran TV, livestream, dan olahraga.
4. **Dokumenter** — konten dokumenter.
5. **Musik** — konten musik.
6. **Lainnya** — tipe konten tidak dikenal atau belum terklasifikasi.

Nilai `tvTypes` di `plugins.json` tetap dipertahankan karena merupakan metadata sumber untuk Cloudstream. `list_provider.json` menjadi sumber kontrol nama, bahasa, dan kategori: nama/bahasa diterapkan ke `plugins.json`, sedangkan kategori diterapkan ke `kategori.json` tanpa menimpa `tvTypes`. Nomor provider adalah ID permanen; URL menjadi kunci pencocokan. Provider baru mendapat nomor berikutnya dan nomor yang sudah ada tidak digeser. Tipe yang tidak dikenal dan entri yang tidak memiliki klasifikasi dimasukkan ke **Lainnya**. Torrent adalah metode distribusi, bukan kategori konten.

## Kebijakan kualitas dan penghapusan

- Hanya HTTP 404/410 yang terkonfirmasi setelah percobaan ulang yang boleh dipindahkan ke `hapus.txt`.
- HTTP 401, 403, 429, timeout, kegagalan DNS, gangguan jaringan, dan respons yang belum pasti bukan bukti URL mati.
- Paket harus berupa ZIP valid, lolos CRC, memiliki tepat satu `manifest.json`, memenuhi field wajib, dan memuat DEX.
- Paket yang gagal validasi kompatibilitas statis dikeluarkan dari katalog dan dicatat di `blokir-kualitas.json` agar tidak diimpor ulang. Ini tidak menyatakan URL-nya mati.
- Peringatan metadata tidak otomatis menyebabkan penghapusan. Perbaikan metadata hanya dilakukan bila ada bukti dari paket atau sumber.
- Konflik `internalName` tidak otomatis dihapus karena bisa mewakili provider berbeda. Binary identik hanya dideduplikasi setelah hash diverifikasi.
- Konten NSFW dikeluarkan dari katalog dan dicatat terpisah di `blokir-dewasa.json`.
- Audit workflow bersifat statis; lulus pemeriksaan ZIP/manifest bukan bukti pengujian runtime di aplikasi Android Cloudstream.

## Otomatisasi

GitHub Actions dijadwalkan setiap hari pukul **03.00 WIB** (20.00 UTC) dan dapat dijalankan manual melalui `workflow_dispatch`.

Alur kerja:
1. Membaca dan memvalidasi `list_provider.json`; menerapkan nama/bahasa ke `plugins.json` dan kategori ke indeks kategori.
2. Menyaring provider agar hanya bahasa `id` dan `en` yang dipertahankan.
3. Menemukan repository sumber dengan istilah pencarian Inggris/Indonesia; sumber baru hanya diterima bila metadata plugin memuat bahasa `id` atau `en`.
4. Memfilter daftar blokir NSFW dan kualitas sebelum audit maupun impor.
5. Memeriksa paket katalog; hanya 404/410 terkonfirmasi yang diarsipkan.
6. Memulihkan paket dari arsip jika kembali tersedia dan memenuhi aturan.
7. Mengimpor plugin baru berbahasa `id`/`en` yang lolos pemeriksaan dan tidak masuk daftar blokir.
8. Menjalankan quality gate ZIP, manifest, DEX, metadata, dan konflik provider.
9. Memperbarui kategori dari kontrol, menambahkan provider baru ke `list_provider.json` dengan nomor permanen, lalu memperbarui README dan menyimpan perubahan ke `main`.

## Status otomatis

<!-- AUTO-SYNC-STATUS:START -->
Status sinkronisasi akan diperbarui oleh GitHub Actions.
<!-- AUTO-SYNC-STATUS:END -->

<!-- AUTO-WORKFLOW-FINAL:START -->
Status quality gate dan ringkasan audit akan diperbarui oleh GitHub Actions.
<!-- AUTO-WORKFLOW-FINAL:END -->

## Batasan audit

Audit otomatis memeriksa integritas paket dan konsistensi metadata secara statis. Audit tidak menjalankan plugin di aplikasi Cloudstream, tidak menjamin layanan sumber selalu aktif, dan tidak membuktikan keamanan konten atau situs tujuan. Pengujian runtime tetap memerlukan perangkat Android dengan aplikasi Cloudstream.
