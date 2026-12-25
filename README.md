# Cloudstream Extensions Repository

Katalog ekstensi Cloudstream yang mengumpulkan metadata dan tautan distribusi plugin dalam satu berkas `plugins.json`.

## Isi repository

| Berkas | Fungsi |
|---|---|
| `plugins.json` | Daftar metadata plugin dan URL unduhan berkas ekstensi `.cs3`. |
| `README.md` | Dokumentasi struktur, pemeliharaan, dan kebijakan audit repository. |
| `hapus.txt` | Daftar URL/entri yang telah dikonfirmasi tidak aktif dan dikeluarkan dari katalog. Berkas ini dibuat saat hasil audit terverifikasi tersedia. |

## Struktur metadata plugin

Setiap objek plugin di `plugins.json` dapat memuat properti berikut:

- `name`: nama plugin yang ditampilkan.
- `internalName`: nama internal provider.
- `url`: URL unduhan berkas plugin `.cs3`.
- `repositoryUrl`: repository sumber plugin.
- `fileHash`: hash berkas untuk pemeriksaan integritas.
- `fileSize`: ukuran berkas dalam byte.
- `version`: versi plugin.
- `apiVersion`: versi API plugin.
- `status`: status metadata plugin.
- `language`: bahasa konten.
- `authors`: daftar pembuat plugin.
- `tvTypes`: kategori konten yang didukung.
- `description`: ringkasan fungsi plugin.
- `iconUrl`: URL ikon plugin.

Tidak semua properti harus diasumsikan selalu tersedia. Pertahankan format dan tipe data sesuai skema yang digunakan katalog.

## Kebijakan audit URL

Tujuan audit adalah memastikan bahwa `plugins.json` hanya memuat URL unduhan plugin yang masih dapat diakses dan layak digunakan.

1. Periksa setiap URL `url` secara langsung, ikuti redirect, dan catat URL tujuan akhirnya.
2. Gunakan permintaan GET untuk menguji unduhan. Jika memakai HEAD sebagai pemeriksaan awal, lakukan GET ketika HEAD ditolak atau tidak didukung.
3. Anggap HTTP 200 sebagai indikasi akses berhasil, lalu periksa bahwa respons benar-benar berisi berkas plugin yang masuk akal—bukan halaman HTML error atau halaman challenge.
4. HTTP 404 dan 410 merupakan indikasi kuat bahwa artefak sudah tidak tersedia. Verifikasi ulang sebelum menghapus entri.
5. HTTP 401, 403, 429, timeout, kegagalan DNS, dan gangguan sementara **bukan bukti URL mati**. Tandai sebagai belum dapat dipastikan dan lakukan pemeriksaan ulang.
6. Periksa juga apakah repository sumber masih ada, berganti nama, atau diarsipkan. Status repository sumber tidak otomatis membuktikan URL artefak `.cs3` mati.
7. Untuk setiap entri yang terbukti tidak aktif, catat URL, nama plugin, hasil pemeriksaan, dan tanggal pemeriksaan di `hapus.txt`; kemudian keluarkan entri tersebut dari `plugins.json`.
8. Validasi JSON setelah perubahan. Jangan menghapus entri hanya karena alat pemeriksa tidak dapat membaca format biner.

## Integritas dan pemeliharaan

- Jangan mengubah URL, hash, ukuran, atau metadata plugin berdasarkan perkiraan.
- Jika berkas `.cs3` berhasil diunduh, hitung ulang hash dan ukuran dari berkas aktual sebelum memperbarui metadata.
- Hindari duplikasi `internalName` yang tidak disengaja. Jika ada nama plugin yang sama dari sumber berbeda, verifikasi identitas dan tujuan masing-masing sebelum menggabungkan atau menghapus.
- Simpan perubahan dalam commit yang menjelaskan pekerjaan yang dilakukan.
- Lakukan pemeriksaan ulang berkala karena URL distribusi dan repository sumber dapat berubah.

## Catatan audit

Pemeriksaan inventaris pada 26 Desember 2026 menemukan 39 entri plugin di `plugins.json`. Sejumlah repository sumber terdeteksi berganti nama atau diarsipkan, tetapi kondisi tersebut tidak cukup untuk menyatakan URL unduhan artefak mati.

Pada saat catatan ini dibuat, status HTTP seluruh URL unduhan `.cs3` belum terverifikasi secara langsung. Karena itu, tidak ada entri yang dihapus hanya berdasarkan kegagalan alat membaca berkas biner. `plugins.json` tetap dipertahankan sampai hasil pemeriksaan unduhan memberikan bukti yang memadai.

---

Dokumentasi ini mengikuti kondisi repository yang telah diperiksa dan harus diperbarui setiap kali struktur atau kebijakan katalog berubah.
