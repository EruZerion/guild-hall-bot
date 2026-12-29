# Catatan Pengujian Model Party Finder

## Ringkasan

Model di `src/party_finder.py` terdiri dari dua dataclass: `Member` dan
`Party`. Dokumen ini merangkum perilaku yang **benar-benar dihasilkan kode**
saat ini beserta skenario uji yang bisa dipakai sebagai dasar test suite.

## Perilaku terverifikasi

Menjalankan `python src/party_finder.py` memberi keluaran:

```text
Arfan masuk party A1B2 (1/4).
Catur masuk party A1B2 (2/4).
Arfan sudah ada di party ini.
[A1B2] Monster Hunter · 18 Dec 20:00 · 2/4 → Arfan (hunter), Catur (support)
```

## Tabel skenario

| Skenario | Kondisi awal | Aksi | Hasil yang diharapkan |
|---|---|---|---|
| Gabung normal | slot tersedia, belum anggota | `gabung(Member(1,"Arfan"))` | `"Arfan masuk party A1B2 (1/4)."` |
| Duplikat | `user_id` sudah ada, party belum penuh | `gabung(Member(1,"Arfan"))` | `"Arfan sudah ada di party ini."` |
| Party penuh | `len(anggota) == kapasitas` | `gabung(member_baru)` | `"Party sudah penuh."` |
| Penuh + duplikat | penuh dan `user_id` sudah ada | `gabung(member_lama)` | `"Party sudah penuh."` — cek kapasitas **didahulukan** |
| Keluar sebagai anggota | `user_id` ada | `keluar(1)` | `"Keluar dari party."` |
| Keluar bukan anggota | `user_id` tidak ada | `keluar(99)` | `"Kamu bukan anggota party ini."` |
| Sisa slot | 2 anggota, kapasitas 4 | `party.sisa_slot` | `2` |
| Ringkas kosong | tanpa anggota | `ringkas()` | `"[A1B2] Monster Hunter · 18 Dec 20:00 · 0/4 → kosong"` |
| Ringkas terisi | 2 anggota | `ringkas()` | daftar `nama (peran)` dipisah koma |

## Contoh unit test

Simpan sebagai `tests/test_party_finder.py`:

```python
import unittest
from datetime import datetime

from src.party_finder import Member, Party


class PartyTest(unittest.TestCase):
    def setUp(self):
        self.party = Party("A1B2", "Monster Hunter", datetime(2026, 12, 18, 20, 0))

    def test_gabung_normal(self):
        pesan = self.party.gabung(Member(1, "Arfan", "hunter"))
        self.assertEqual(pesan, "Arfan masuk party A1B2 (1/4).")

    def test_gabung_duplikat(self):
        self.party.gabung(Member(1, "Arfan"))
        self.assertEqual(self.party.gabung(Member(1, "Arfan")), "Arfan sudah ada di party ini.")

    def test_party_penuh_didahulukan(self):
        self.party.kapasitas = 1
        self.party.gabung(Member(1, "Arfan"))
        self.assertEqual(self.party.gabung(Member(1, "Arfan")), "Party sudah penuh.")

    def test_keluar_bukan_anggota(self):
        self.assertEqual(self.party.keluar(99), "Kamu bukan anggota party ini.")

    def test_ringkas_kosong(self):
        self.assertIn("→ kosong", self.party.ringkas())


if __name__ == "__main__":
    unittest.main()
```

Jalankan dengan:

```bash
python -m unittest discover -s tests -v
```

## Batasan saat ini

- `kapasitas` tidak divalidasi; nilai `0` atau negatif membuat party langsung
  dianggap penuh.
- `kode` party tidak dicek unik di mana pun.
- `jadwal` adalah `datetime` naif (tanpa zona waktu).
- Model belum menangani penyimpanan atau konkurensi; semua state ada di memori.

## Checklist kontributor

- [ ] Setiap perubahan pada `gabung()` atau `keluar()` disertai test yang
      mencakup kasus normal, duplikat, dan batas kapasitas.
- [ ] Urutan pengecekan (kapasitas sebelum duplikat) diuji secara eksplisit.
- [ ] Format `ringkas()` (`%d %b %H:%M`) tidak berubah tanpa memperbarui
      dokumen ini.
- [ ] Pesan keluaran yang diubah tidak memecah test yang membandingkan string.
