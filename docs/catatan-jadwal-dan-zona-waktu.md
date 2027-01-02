# Catatan: Jadwal dan Zona Waktu

## Ringkasan

`Party.jadwal` bertipe `datetime` dan saat ini hanya dipakai oleh `ringkas()`
dengan format `%d %b %H:%M`. Model belum menyimpan zona waktu secara eksplisit,
belum mengonversi waktu, dan belum memvalidasi apakah jadwal sudah lewat.
Catatan ini merangkum perilaku kode yang ada sekarang, lalu memberi
rekomendasi pengelolaan jadwal WIB.

## Pemakaian di kode

| Elemen | Tipe | Dipakai di | Keterangan |
|---|---|---|---|
| `jadwal` | `datetime` | `Party.__init__`, `Party.ringkas()` | Waktu mulai party |
| `%d` | format | `ringkas()` | Tanggal dua digit, mis. `18` |
| `%b` | format | `ringkas()` | Nama bulan singkat sesuai locale sistem, mis. `Dec` |
| `%H:%M` | format | `ringkas()` | Jam 24-jam, tanpa detik |

Contoh nyata:

```python
from datetime import datetime
from src.party_finder import Party

party = Party("A1B2", "Monster Hunter", datetime(2026, 12, 18, 20, 0))
print(party.ringkas())
# [A1B2] Monster Hunter · 18 Dec 20:00 · 0/4 → kosong
```

Perhatikan bahwa keluaran `ringkas()` **tidak memuat tahun dan tidak memuat
label zona waktu**. Dua party dengan jadwal berbeda tahun atau beda zona bisa
tampil identik.

## Naif vs aware

Python membedakan dua jenis `datetime`:

| Jenis | Contoh | `tzinfo` | Perbandingan |
|---|---|---|---|
| Naif | `datetime(2026, 12, 18, 20, 0)` | `None` | Hanya bisa dibandingkan dengan sesama naif |
| Aware | `datetime(2026, 12, 18, 20, 0, tzinfo=WIB)` | Terisi | Bisa dikonversi dan dibandingkan lintas zona |

Membandingkan keduanya melempar `TypeError`:

```text
TypeError: can't compare offset-naive and offset-aware datetimes
```

Ini penting begitu ada pengecekan seperti `if party.jadwal < datetime.now():`.

## Contoh konversi WIB

```python
from datetime import datetime, timedelta, timezone

WIB = timezone(timedelta(hours=7))  # UTC+7, tanpa DST

jadwal_wib = datetime(2026, 12, 18, 20, 0, tzinfo=WIB)
jadwal_utc = jadwal_wib.astimezone(timezone.utc)

print(jadwal_utc)      # 2026-12-18 13:00:00+00:00
print(f"{jadwal_wib:%d %b %H:%M} WIB")  # 18 Dec 20:00 WIB
```

| Representasi | Nilai | `ringkas()` menampilkan |
|---|---|---|
| Naif, dianggap WIB | `datetime(2026, 12, 18, 20, 0)` | `18 Dec 20:00` |
| Aware WIB | `datetime(2026, 12, 18, 20, 0, tzinfo=WIB)` | `18 Dec 20:00` |
| Aware UTC | `datetime(2026, 12, 18, 13, 0, tzinfo=timezone.utc)` | `18 Dec 13:00` |

Baris terakhir menunjukkan jebakan utamanya: `ringkas()` menampilkan jam
apa adanya dari objek `datetime`, tanpa mengonversi ke WIB lebih dulu.

## Rekomendasi (belum diterapkan)

- Simpan jadwal dalam UTC di penyimpanan, konversi ke WIB hanya saat
  ditampilkan ke pengguna.
- Sertakan label zona waktu pada pesan konfirmasi, mis. `20:00 WIB`.
- Untuk Discord, pertimbangkan timestamp bawaan seperti `<t:1766...:t>` agar
  setiap pengguna melihat waktunya dalam zona masing-masing.
- Validasi jadwal di masa depan sebelum party dibuat.
- Tetapkan satu kebijakan: semua `datetime` naif dianggap WIB, atau semua
  aware. Jangan campur keduanya dalam satu daftar party.

## Checklist kontributor

- [ ] Konsisten menggunakan naif-atau-aware dalam satu alur data.
- [ ] Jangan membandingkan `jadwal` dengan `datetime.now()` tanpa menyamakan
      `tzinfo` lebih dulu.
- [ ] Uji tampilan `ringkas()` pada jadwal lintas tahun dan lintas zona.
- [ ] Perbarui tabel di dokumen ini bila format `ringkas()` berubah.
