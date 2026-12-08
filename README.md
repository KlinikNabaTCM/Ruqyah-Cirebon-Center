# Ruqyah Cirebon Center

Dashboard pemilik tersedia di /admin. Data awal ada di server/defaults.json. Dashboard menyimpan konten bersama dalam satu dokumen JSON di R2 dengan pemeriksaan versi untuk mencegah tab lama menimpa perubahan baru. Identitas pemilik diperiksa pada server melalui header identitas dari Sites. Keranjang herbal tetap tersimpan per perangkat.

Jalankan python build.py untuk membuat Worker dan asetnya. Situs memakai binding BUCKET. Sesudah menyimpan di dashboard, buka ulang halaman pengunjung untuk melihat perubahan.
