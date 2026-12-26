# Model Party Finder (`src/party_finder.py`)

Catatan ini menjelaskan model data party finder yang ada di `src/party_finder.py`:
struktur kelas, aturan validasi, dan keluaran yang dihasilkan.

## Ringkasan

Model dibangun dari dua `dataclass` sederhana tanpa dependensi eksternal:

| Kelas | Peran | Field wajib |
|---|---|---|
| `Member` | satu pengguna Discord di dalam party | `user_id`, `nama` |
| `Party` | satu sesi party untuk satu game | `kode`, `game`, `jadwal` |

## Struktur `Member`

| Field | Tipe | Default | Keterangan |
|---|---|---|---|
| `user_id` | `int` | - | ID unik pengguna; dipakai untuk mencegah duplikat |
| `nama` | `str` | - | Nama tampilan anggota |
| `peran` | `str` | `"anggota"` | Teks bebas; contoh di kode: `hunter`, `support` |

## Struktur `Party`

| Field / properti | Tipe | Default | Keterangan |
|---|---|---|---|
| `kode` | `str` | - | Kode undangan party, mis. `A1B2` |
| `game` | `str` | - | Nama game, mis. `Monster Hunter` |
| `jadwal` | `datetime` | - | Waktu mulai party |
| `kapasitas` | `int` | `4` | Jumlah slot maksimum |
| `anggota` | `list[Member]` | `[]` | Daftar anggota aktif |
| `sisa_slot` | `int` (property) | - | `kapasitas - len(anggota)` |
| `gabung(member)` | `str` | - | Tambah anggota, kembalikan pesan status |
| `keluar(user_id)` | `str` | - | Hapus anggota berdasarkan ID |
| `ringkas()` | `str` | - | Ringkasan satu baris party |

## Aturan `gabung()`

Urutan pemeriksaan penting untuk dipahami:

1. Jika `sisa_slot <= 0`, kembalikan `Party sudah penuh.`
2. Jika `user_id` sudah terdaftar (walaupun nama berbeda), kembalikan
   `<nama> sudah ada di party ini.`
3. Selain itu, anggota ditambahkan dan pesan sukses
   `<nama> masuk party <kode> (<isi>/<kapasitas>).` dikembalikan.

> Catatan: cek kapasitas dijalankan **sebelum** cek duplikat. Jadi bila party
> sudah penuh, anggota yang sebenarnya sudah terdaftar tetap menerima pesan
> `Party sudah penuh.`

## Contoh penggunaan

```python
from datetime import datetime
from src.party_finder import Member, Party

party = Party("A1B2", "Monster Hunter", datetime(2026, 12, 18, 20, 0))
print(party.gabung(Member(1, "Arfan", "hunter")))
print(party.gabung(Member(2, "Catur", "support")))
print(party.gabung(Member(1, "Arfan")))   # duplikat user_id
print(party.ringkas())
```

Keluaran nyata dari `python src/party_finder.py`:

```text
Arfan masuk party A1B2 (1/4).
Catur masuk party A1B2 (2/4).
Arfan sudah ada di party ini.
[A1B2] Monster Hunter · 18 Dec 20:00 · 2/4 → Arfan (hunter), Catur (support)
```

Format `ringkas()` adalah
`[<kode>] <game> · <tanggal bulan jam> · <isi>/<kapasitas> → <daftar anggota atau "kosong">`.
Nama bulan mengikuti locale sistem (`%b`), sehingga pada locale default tampil
seperti `18 Dec`.

## Batasan saat ini

- `keluar()` hanya menghapus berdasarkan `user_id`; tidak ada notifikasi ke party.
- Tidak ada validasi bahwa `kapasitas` bernilai positif; nilai negatif akan
  membuat `sisa_slot` negatif.
- Belum ada pengecekan jadwal (`expired`), penyimpanan, atau integrasi Discord.

## Checklist kontributor

- [ ] `user_id` unik per anggota; gunakan `Member` baru untuk pengguna berbeda.
- [ ] `kapasitas` diisi bilangan bulat positif.
- [ ] Pesan status dikembalikan, bukan dicetak langsung, agar bisa dikirim bot.
- [ ] Jalankan `python src/party_finder.py` dan pastikan keluarannya sesuai.
- [ ] Perbarui `docs/alur-party-finder.md` bila aturan `gabung()`/`keluar()` berubah.
