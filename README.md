# Indo Humanizer

Skill AI berbahasa Indonesia untuk menghasilkan respons dan suntingan teks yang luwes, bebas gaya klise AI (*AI slop*), dan selaras dengan gaya ketikan pribadi penutur asli.

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Format](https://img.shields.io/badge/standard-SKILL.md-green.svg)

## Daftar Isi

- [Katalog Skill](#katalog-skill)
- [Fitur Utama](#fitur-utama)
- [Cara Pasang (Getting Started)](#cara-pasang-getting-started)
- [Contoh Penggunaan](#contoh-penggunaan)
- [Kustomisasi](#kustomisasi)
- [Struktur Proyek](#struktur-proyek)
- [Lisensi](#lisensi)

## Katalog Skill

| Nama Skill | Perintah | Fungsi Singkat | Lokasi |
|---|---|---|---|
| `indo-humanizer` | Otomatis / `/human` | Menulis dan menyunting teks bahasa Indonesia agar natural, adaptif, dan bebas pola kaku AI | [SKILL.md](skills/indo-humanizer/SKILL.md) |

## Fitur Utama

- **Adaptive Register:** otomatis menyesuaikan gaya antara mode kasual (*chat*), semi-formal (`/human dosen`), dan formal/akademik (`/human formal` sesuai KBBI/EYD).
- **Anti-AI Slop:** melarang total tanda pisah panjang (*em-dash* / *en-dash*), pembuka dan penutup ala CS, pola tiga serangkai berlebihan, serta terjemahan kaku dari bahasa Inggris.
- **Personal Voice:** mendukung profil gaya ketikan pribadi pada mode kasual lengkap dengan batas *no-overacting* dan *anti-list* kata.

## Cara Pasang (Getting Started)

### 1. Via `npx` (Disarankan)

```bash
npx skills add erdypwr/indo-humanizer
```

### 2. Pasang Manual (Antigravity / Agen Lokal)

Salin folder skill ke direktori global skill agen kamu:

```powershell
Copy-Item -Recurse "skills/indo-humanizer" "$HOME/.gemini/config/skills/indo-humanizer"
```

### 3. Upload ke Gemini App

1. Buka Gemini (`gemini.google.com`) -> **Menu** -> **Customize** -> **Skills**.
2. Klik **Create** -> **Upload**, lalu pilih folder `skills/indo-humanizer` atau file `SKILL.md`.

## Contoh Penggunaan

- **Otomatis:** cukup ajak ngobrol dalam bahasa Indonesia, skill langsung aktif menyesuaikan konteks.
- **Mode Santai:** `/human chat rapihin kalimat ini buat balas chat teman`
- **Mode Dosen / Kampus:** `/human dosen buatin pesan izin telat ke dosen`
- **Mode Akademik / Laporan:** `/human formal rapihin paragraf bab 2 laporan PKL ini`

## Kustomisasi

Bagian **Gaya Khas Pengguna** di [SKILL.md](skills/indo-humanizer/SKILL.md#gaya-khas-pengguna-personal-voice) disusun mengikuti gaya ketikan pribadi penulis. Jika ingin menyesuaikan dengan gaya bahasa kamu sendiri (misalnya pilihan kata ganti, partikel, singkatan, atau contoh kalimat referensi), silakan ubah bagian tersebut sebelum memasang atau mengunggah skill.

## Struktur Proyek

```text
.
├── skills/
│   └── indo-humanizer/
│       └── SKILL.md               # Definisi utama skill
├── .gitignore                     # Mengabaikan file sensitif, log, & file sementara
├── LICENSE                        # Lisensi MIT
└── README.md                      # Dokumentasi utama
```

## Lisensi

Proyek ini menggunakan lisensi [MIT](LICENSE).
