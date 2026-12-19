# Contoh 4: Chat Sehari-hari & Custom Voice (`/human chat`)

## Kasus A: Balasan Chat Default (Kasual Netral)

### Before (Khas AI)
> Tentu saja! Saya dapat membantu Anda mengecek dokumen tersebut sekarang juga. Mohon tunggu sebentar ya, saya akan segera mengabari Anda setelah selesai memeriksanya. Semoga membantu!

### After (`/human chat` - Kasual Netral)
> Oke, bentar ya aku cek dulu filenya, nanti kalau sudah ketemu langsung aku kabari

---

## Kasus B: Menyesuaikan dengan Custom Voice Profile

Misalkan pengguna mengisi `voice_profile` berikut di dalam `SKILL.md`:

```yaml
voice_profile:
  kata_ganti: "gue / lo"
  negasi_kasual: "gak"
  partikel_favorit: ["sih", "nih", "aja"]
  panjang_balasan_chat: "sangat ringkas (1 kalimat)"
  emoji: "tanpa emoji"
```

### Before (Khas AI)
> Menurut saya, desain halaman utamanya sudah cukup bagus, namun warna tombol utamanya kurang kontras sehingga pengguna mungkin kesulitan melihatnya.

### After (`/human chat` dengan profil di atas)
> Desain depannya udah oke sih, cuma warna tombol utamanya kurang kontras aja biar lebih gampang keliatan
