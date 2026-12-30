# Catatan Pemetaan Command ke Model

Repo ini berisi **spesifikasi** bot, sementara satu-satunya kode yang ada saat
ini adalah model party finder di `src/party_finder.py`. Catatan ini memetakan
command yang direncanakan (`/party ...`, `/achievement`) ke API model yang
**sudah tersedia**, dan menandai mana yang masih berupa rencana.

Tujuannya supaya pembaca tidak mengira fitur yang belum diimplementasikan
sudah berjalan.

## Status ringkas

| Command (rencana) | Sumber spesifikasi | Didukung model? | API yang dipakai |
|---|---|---|---|
| `/party buat` | `README.md`, `konfigurasi-bot.md` | Sebagian | Konstruktor `Party(kode, game, jadwal, kapasitas)` |
| `/party gabung` | `alur-join-party.md` | Ya | `Party.gabung(member)` |
| `/party keluar` | `event-handling-dan-cooldown.md` | Ya | `Party.keluar(user_id)` |
| `/party daftar` | `alur-join-party.md` | Sebagian | `Party.ringkas()` (satu party, bukan daftar semua party) |
| `/party batal` | `alur-party-finder.md` | Belum | - |
| `/achievement` | `README.md`, `skema-database.md` | Belum | - |
| Penyimpanan party | `skema-database.md` | Belum | State hanya di memori |

Keterangan:

- **Ya** - method benar-benar ada di `src/party_finder.py`.
- **Sebagian** - sebagian perilaku ada, tetapi tidak lengkap terhadap spesifikasi.
- **Belum** - belum ada kode sama sekali; hanya dokumen.

## Struktur model yang ada

| Kelas | Anggota | Keterangan |
|---|---|---|
| `Member` | `user_id`, `nama`, `peran` | `peran` default `"anggota"` |
| `Party` | `kode`, `game`, `jadwal`, `kapasitas`, `anggota` | `kapasitas` default `4` |
| `Party` | `sisa_slot` (property) | `kapasitas - len(anggota)` |
| `Party` | `gabung()`, `keluar()`, `ringkas()` | Mengembalikan teks, bukan mencetak |

## Contoh nyata

Skenario: party berkapasitas 3, diisi sampai penuh, lalu satu anggota keluar.
Keluaran di bawah adalah hasil eksekusi nyata.

```python
from datetime import datetime
from src.party_finder import Member, Party

party = Party("A1B2", "Monster Hunter", datetime(2026, 12, 18, 20, 0), kapasitas=3)
print(party.gabung(Member(1, "Arfan", "hunter")))    # Arfan masuk party A1B2 (1/3).
print(party.gabung(Member(2, "Catur", "support")))   # Catur masuk party A1B2 (2/3).
print(party.gabung(Member(3, "Dewi")))               # Dewi masuk party A1B2 (3/3).
print(party.gabung(Member(4, "Eko")))                # Party sudah penuh.
print(party.keluar(2))                              # Keluar dari party.
print("sisa slot:", party.sisa_slot)                # sisa slot: 1
print(party.ringkas())
```

```text
Arfan masuk party A1B2 (1/3).
Catur masuk party A1B2 (2/3).
Dewi masuk party A1B2 (3/3).
Party sudah penuh.
Keluar dari party.
sisa slot: 1
[A1B2] Monster Hunter · 18 Dec 20:00 · 2/3 → Arfan (hunter), Dewi (anggota)
```

## Celah antara spesifikasi dan model

| Spesifikasi | Kenyataan di model | Dampak |
|---|---|---|
| Auto-expire setelah jadwal lewat (`alur-party-finder.md`) | Tidak ada pengecekan `jadwal` | Party kedaluwarsa masih bisa diikuti |
| Satu member satu party per game (`alur-join-party.md`) | Tidak ada registry party global | Aturan ini belum bisa ditegakkan |
| Hapus party + notifikasi (`/party batal`) | Tidak ada method batal | - |
| Achievement dan leaderboard | Tidak ada kelas terkait | - |
| Persistensi database (`skema-database.md`) | Semua state di memori | Hilang saat proses berhenti |
| Validasi `kapasitas` positif | Tidak ada validasi | `kapasitas` 0/negatif langsung dianggap penuh |

## Checklist kontributor

- [ ] Setelah menambah method baru di `src/party_finder.py`, perbarui tabel
      status di dokumen ini (dan `catatan-model-party-finder.md`).
- [ ] Jangan menulis command sebagai "sudah ada" sebelum kodenya ada; tandai
      eksplisit sebagai rencana.
- [ ] Contoh kode di dokumen harus bisa dijalankan persis seperti ditulis
      (`python -m unittest`/menjalankan skrip) dan keluarannya sesuai.
- [ ] Setiap command yang memakai `Member` memastikan `user_id` berasal dari
      Discord, bukan nama, agar cek duplikat di `gabung()` bekerja.
- [ ] Perbaiki `skema-database.md` bila keputusan penyimpanan berubah.
