# ⚙️ Konfigurasi Guild Hall Bot

Spesifikasi konfigurasi bot Discord dan penjelasan parameter setiap command.

## Parameter Global

| Parameter | Tipe | Deskripsi | Default |
|---|---|---|---|
| `prefix` | String | Prefix command untuk bot | `!` |
| `owner_id` | Snowflake | ID pengguna pemilik bot | `123456789` |
| `admin_role` | Snowflake | Role yang berwenang admin | `null` |

## Command Configuration

### `/party`
| Parameter | Tipe | Deskripsi | Contoh |
|---|---|---|---|
| `game` | String | Nama game yang dicari party | `Monster Hunter` |
| `slot` | Integer | Jumlah slot kosong | `4` |
| `waktu` | String | Waktu dalam format HH:MM WIB | `20:00 WIB` |

### `/achievement`
| Parameter | Tipe | Deskripsi | Contoh |
|---|---|---|---|
| `member` | Mention | Tag member achievement | `@Alice` |

### `/party buat`
| Parameter | Tipe | Deskripsi | Contoh |
|---|---|---|---|
| `game` | String | Nama game | `Genshin Impact` |
| `waktu` | String | Jadwal | `19:00 WIB` |

## Database Schema (Rencana)

| Tabel | Kolom | Tipe |
|---|---|---|
| `members` | `id` | INTEGER (PK) |
| `members` | `discord_id` | TEXT (UNIQUE) |
| `members` | `username` | TEXT |
| `members` | `total_achievement` | INTEGER (default: 0) |

| Tabel | Kolom | Tipe |
|---|---|---|
| `parties` | `id` | INTEGER (PK) |
| `parties` | `game` | TEXT |
| `parties` | `slot` | INTEGER |
| `parties` | `waktu` | TEXT |
| `parties` | `created_by` | INTEGER (FK) |

## Environment Variables

| Nama | Deskripsi |
|---|---|
| `BOT_TOKEN` | Token Discord untuk autentikasi bot |
| `DB_PATH` | Path ke file database SQLite |
| `ADMINS` | Komma-separated list user ID pemilik |

> **Catatan**: Konfigurasi ini bersifat statis untuk dokumentasi. Nilai aktual harus diisi melalui file `.env` atau pengaturan bot Discord.
