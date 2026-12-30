# Catatan Menjalankan `src/party_finder.py`

## Ringkasan

`src/party_finder.py` adalah model party finder tanpa dependensi Discord. File
ini bisa dijalankan langsung sebagai demo: blok `if __name__ == "__main__"`
membuat satu party, menambah dua anggota, mencoba menambah anggota ganda, lalu
mencetak ringkasan party.

```bash
python src/party_finder.py
```

Keluaran nyata:

```text
Arfan masuk party A1B2 (1/4).
Catur masuk party A1B2 (2/4).
Arfan sudah ada di party ini.
[A1B2] Monster Hunter · 18 Dec 20:00 · 2/4 → Arfan (hunter), Catur (support)
```

## Metode `Party` dan hasilnya

| Metode | Hasil bila berhasil | Hasil bila gagal |
| --- | --- | --- |
| `gabung(member)` | `"<nama> masuk party <kode> (<n>/<kapasitas>)."` | `"Party sudah penuh."` atau `"<nama> sudah ada di party ini."` |
| `keluar(user_id)` | `"Keluar dari party."` | `"Kamu bukan anggota party ini."` |
| `ringkas()` | `"[<kode>] <game> · <dd Mon HH:MM> · <n>/<kapasitas> → <anggota>"` | Isi anggota `"kosong"` bila belum ada anggota. |

Properti `sisa_slot` mengembalikan `kapasitas - len(anggota)`.

## Urutan pemeriksaan di `gabung()`

1. Jika `sisa_slot <= 0` → party dianggap penuh.
2. Jika `user_id` sudah terdaftar → anggota ganda ditolak.
3. Selain itu anggota ditambahkan ke `anggota`.

Perhatikan bahwa pemeriksaan kapasitas dilakukan **sebelum** pemeriksaan
duplikat, sehingga party penuh selalu melaporkan `"Party sudah penuh."` lebih
dulu.

## Contoh potongan kode

```python
from datetime import datetime
from src.party_finder import Member, Party

party = Party("Z9Y8", "Honkai: Star Rail", datetime(2026, 12, 30, 20, 0), kapasitas=2)
print(party.gabung(Member(10, "Ravenna", "hunter")))   # Ravenna masuk party Z9Y8 (1/2).
print(party.gabung(Member(11, "Ciel", "support")))     # Ciel masuk party Z9Y8 (2/2).
print(party.gabung(Member(12, "Director")))            # Party sudah penuh.
print(party.keluar(11))                               # Keluar dari party.
print(party.ringkas())                                # [Z9Y8] Honkai: Star Rail · 30 Dec 20:00 · 1/2 → Ravenna (hunter)
```

Jalankan potongan di atas dari root repo (atau dengan `PYTHONPATH=.`) agar
`src.party_finder` bisa diimpor.

## Batasan saat ini

- Data hanya di memori; tidak ada penyimpanan ke database.
- `kapasitas` tidak divalidasi, jadi nilai `0` atau negatif membuat party langsung dianggap penuh.
- `jadwal` adalah `datetime` biasa tanpa penanganan zona waktu (contoh memakai waktu lokal).
- `kode` party tidak dijamin unik karena tidak ada registry party.
- Belum ada integrasi Discord; command `/party` masih berupa spesifikasi di `docs/daftar-command.md`.

## Checklist kontributor

- [ ] Menjalankan `python src/party_finder.py` dan memastikan demo tidak error.
- [ ] Menambah test bila mengubah `gabung()`, `keluar()`, atau `ringkas()`.
- [ ] Memperbarui tabel metode di catatan ini bila ada metode baru.
- [ ] Menjaga model tetap bebas dari import Discord agar mudah diuji.
