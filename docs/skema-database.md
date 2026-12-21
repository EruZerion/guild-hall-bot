# Skema Database Guild Hall Bot

Struktur basis data untuk menyimpan member, party, dan achievement member.

## Tabel Utama

### `members`
Simpan data dasar member Discord.

| Kolom | Tipe | Deskripsi |
|-------|------|-----------|
| `member_id` | VARCHAR(32) | ID member (discord_id) |
| `discord_id` | VARCHAR(32) | ID unik Discord (untuk pencocokan) |
| `username` | VARCHAR(100) | Username Discord |
| `nickname` | VARCHAR(100) | Nickname di server |
| `role` | VARCHAR(50) | Role utama (owner, admin, member) |
| `joined_date` | DATETIME | Tanggal bergabung ke guild |
| `last_seen` | DATETIME | Tanggal terakhir aktif |
| `points` | INT | Skor achievement |

### `parties`
Simpan data party yang sedang berlangsung atau direncanakan.

| Kolom | Tipe | Deskripsi |
|-------|------|-----------|
| `party_id` | VARCHAR(32) | ID party unik |
| `title` | VARCHAR(100) | Judul party (misal: "MH200 slot:4") |
| `game` | VARCHAR(50) | Game yang dimainkan |
| `server` | VARCHAR(50) | Server Discord |
| `captain` | VARCHAR(32) | ID member sebagai kapten |
| `member_count` | INT | Jumlah member yang bergabung |
| `scheduled_time` | DATETIME | Waktu jadwal (format ISO) |
| `status` | ENUM('planning', 'active', 'completed') | Status party |

### `achievements`
Simpan achievement yang diperoleh member.

| Kolom | Tipe | Deskripsi |
|-------|------|-----------|
| `achievement_id` | VARCHAR(32) | ID achievement unik |
| `member_id` | VARCHAR(32) | ID member yang mendapatkan achievement |
| `title` | VARCHAR(100) | Nama achievement (misal: "Explorer") |
| `description` | TEXT | Penjelasan achievement |
| `achieved_at` | DATETIME | Waktu achievement diperoleh |
| `data` | JSON | Data tambahan (misal: lokasi, skor) |

## Hubungan Tabel

- `members.member_id` → `parties.captain` dan `parties.member_count`
- `members.member_id` → `achievements.member_id`
- `parties.party_id` → `members` (jika ingin menyimpan daftar member party)

## Checklist

| Item | Status |
|------|--------|
| Struktur tabel terdefinisi dengan tipe data | [ ] |
| Contoh query SQL untuk mencari member aktif dalam party | [ ] |
| Penjelasan cara mengintegrasikan skema ke kode | [ ] |
| Backup dan migrasi skema (contoh: gunakan alembic/scaffold) | [ ] |

> Catatan: untuk produksi, pertimbangkan normalisasi (terpisahkan party-member relationship) jika jumlah data sangat besar.
