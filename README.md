# Indo Humanizer

Skill AI berbahasa Indonesia untuk menghasilkan respons dan suntingan teks yang luwes, bebas gaya klise AI (*AI slop*), dan selaras dengan gaya ketikan pribadi penutur asli

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Format](https://img.shields.io/badge/standard-SKILL.md-green.svg)

```bash
npx skills add erdypwr/indo-humanizer
```

**Before → After:**
> *"Di era digital yang serba cepat ini, sistem ini memainkan peran krusial dalam meningkatkan produktivitas."*
> → *"Sistem ini bikin kerjaan harian jauh lebih cepat beres."*

## Demo

<div align="center">
  <img src="assets/indo-humanizer-demo.gif" alt="Demo Indo Humanizer" width="100%" />
  <br />
  <sub><a href="assets/indo-humanizer-demo.mp4">Tonton versi MP4 HD (1280×720)</a></sub>
</div>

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

- **Adaptive Register:** otomatis menyesuaikan gaya antara mode kasual (*chat*), kantor (`/human kerja`), kampus (`/human dosen`), editorial/medsos (`/human konten`), dan formal/akademik (`/human formal` sesuai KBBI/EYD).
- **Anti-AI Slop:** melarang total tanda pisah panjang (*em-dash* / *en-dash*), pembuka dan penutup ala CS, pola tiga serangkai berlebihan, serta terjemahan kaku dari bahasa Inggris.
- **Personal Voice & Worked Examples:** mendukung profil gaya ketikan pribadi pada mode kasual, lengkap dengan contoh before-after di `examples/`.
- **Offline Audit Script:** dilengkapi skrip Python tanpa dependensi eksternal (`scripts/audit_indo.py`) untuk mengecek skor naturalness dan mendeteksi pola AI slop.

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

- **Otomatis:** cukup ajak ngobrol dalam bahasa Indonesia, skill langsung aktif menyesuaikan konteks
- **Mode Santai:** `/human chat rapihin kalimat ini buat balas chat teman`
- **Mode Kantor:** `/human kerja rapihin email follow-up proposal ke klien`
- **Mode Dosen / Kampus:** `/human dosen buatin pesan izin telat ke dosen`
- **Mode Konten / Medsos:** `/human konten poles caption LinkedIn ini biar ga kaku`
- **Mode Akademik / Laporan:** `/human formal rapihin paragraf bab 2 laporan PKL ini`

### Cek Skor Teks via Skrip (Opsional)

```bash
python3 skills/indo-humanizer/scripts/audit_indo.py draf.txt
```

Atau langsung lewat `stdin`:

```bash
echo "Di era digital yang serba cepat ini, sistem ini memainkan peran krusial." | python3 skills/indo-humanizer/scripts/audit_indo.py
```

## Kustomisasi

Bagian **Gaya Khas Pengguna** di [SKILL.md](skills/indo-humanizer/SKILL.md#gaya-khas-pengguna-personal-voice) disusun mengikuti gaya ketikan pribadi penulis. Jika ingin menyesuaikan dengan gaya bahasa kamu sendiri (misalnya pilihan kata ganti, partikel, singkatan, atau contoh kalimat referensi), silakan ubah bagian tersebut sebelum memasang atau mengunggah skill

## Struktur Proyek

```text
.
├── assets/
│   ├── indo-humanizer-demo.gif                # Preview GIF penggunaan skill
│   └── indo-humanizer-demo.mp4                # Video demo penggunaan skill
├── skills/
│   └── indo-humanizer/
│       ├── SKILL.md                           # Definisi utama skill
│       ├── examples/                          # Contoh before-after per register
│       │   ├── 01-akademik-dan-laporan.md
│       │   ├── 02-email-kerja-dan-dosen.md
│       │   ├── 03-artikel-blog-dan-medsos.md
│       │   └── 04-chat-dan-custom-voice.md
│       └── scripts/
│           └── audit_indo.py                  # Skrip Python cek skor AI-slop
├── .gitignore                                 # Mengabaikan file sensitif, log, & file sementara
├── LICENSE                                    # Lisensi MIT
└── README.md                                  # Dokumentasi utama
```

## Lisensi

Proyek ini menggunakan lisensi [MIT](LICENSE)
