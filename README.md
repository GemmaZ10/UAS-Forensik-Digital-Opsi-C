# UAS Forensik Digital – Opsi C

## Deskripsi Proyek

Proyek ini merupakan simulasi investigasi forensik digital pada kasus spear phishing dan steganografi gambar menggunakan data dummy.

## Tujuan

- Memeriksa integritas barang bukti digital.
- Menganalisis header email dan autentikasi.
- Merekonstruksi riwayat browser.
- Mengekstrak pesan steganografi LSB.
- Menganalisis anomali timestamp.
- Membuat timeline kejadian.

## Struktur Proyek

- `analisis.py` — kode analisis Python.
- `bukti_asli/` — barang bukti dummy.
- `salinan_kerja/` — salinan untuk pemeriksaan.
- `hash_asli.json` — hash barang bukti asli.
- `hash_salinan.json` — hash salinan kerja.

## Data Dummy

- email.eml
- History
- Cookies
- Login Data
- Web Data
- lampiran.png
- metadata_simulasi.json

## Hasil Analisis

- IP relay simulasi: 192.0.2.44
- SPF: fail
- DKIM: none
- DMARC: fail
- URL simulasi: https://portal-verifikasi.example/login
- Waktu kunjungan: 10 Desember 2026, 09.16 WIB
- Pesan LSB: PESAN SIMULASI: Arsip demo diperiksa pukul 09.18 WIB.

Metadata timestamp merupakan simulasi atribut NTFS.

## Cara Menjalankan

Gunakan Python 3.

Jalankan perintah berikut dari folder utama proyek.

```bash
python analisis.py
```

## Catatan

Seluruh data dalam proyek ini dibuat untuk keperluan pembelajaran dan simulasi akademik.

## Identitas

Nama: [Nama Kamu]

NPM: [NPM Kamu]

Program Studi: Sistem Informasi

Universitas: Universitas Pancasakti Tegal

Tahun: 2026
