# Catatan: Event Handling dan Cooldown

Event handling menangani interaksi pengguna (perintah, tombol, reaksi) dan melindungi bot dari spam melalui cooldown (jeda antar pemakaian perintah).

## Alur Event
1. User mengirim perintah ke bot.
2. Bot memeriksa cooldown per user per perintah.
3. Jika masih dalam jeda, bot menolak dan menyisakan waktu tunggu.
4. Jika lolos, eksekusi perintah dan catat waktu terakhir digunakan.

## Contoh implementasi cooldown (Python)

```python
from time import time
from collections import defaultdict

cooldowns: dict[tuple[int, str], float] = {}
COOLDOWN_DETIK = 30

def cek_cooldown(user_id: int, perintah: str) -> int | None:
    kunci = (user_id, perintah)
    terakhir = cooldowns.get(kunci)
    if terakhir is None:
        return None
    sisa = int(COOLDOWN_DETIK - (time() - terakhir))
    return sisa if sisa > 0 else None

def catat_pakai(user_id: int, perintah: str) -> None:
    cooldowns[(user_id, perintah)] = time()
```

## Tabel event dan tanggapan

| Event | Sumber | Tanggapan bot | Cooldown |
|-------|--------|---------------|----------|
| `/daftar` | Pesan | Daftarkan user ke party | 30 detik |
| `/gabung` | Pesan | Gabung ke party kode | 10 detik |
| `/keluar` | Pesan | Keluar dari party | 10 detik |
| Reaksi tombol | Interaksi | Konfirmasi pilihan | 5 detik |

## Checklist implementasi

- [ ] Simpan waktu terakhir pakai per (user_id, perintah)
- [ ] Tolak pemakaian dalam jeda dengan pesan waktu tersisa
- [ ] Reset cooldown setelah waktu tunggu habis
- [ ] Pisahkan cooldown antar perintah, bukan global
- [ ] Uji dengan memanggil perintah berulang kali dalam jeda

> Cooldown di atas menggunakan memori saat runtime; untuk bot yang berjalan lamanya, gantikan dengan Redis atau database agar data tidak hilang saat restart.
