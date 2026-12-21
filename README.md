<div align="center">

# 🏰 Guild Hall Bot

### Spesifikasi bot Discord untuk komunitas gaming

[![Status](https://img.shields.io/badge/status-konsep%20%26%20dokumentasi-8A2BE2?style=for-the-badge)](#)
[![License](https://img.shields.io/badge/license-MIT-blue?style=for-the-badge)](LICENSE)
[![PRs](https://img.shields.io/badge/PRs-welcome-brightgreen?style=for-the-badge)](#)
[![Made with](https://img.shields.io/badge/made%20with-%E2%9D%A4%20%26%20markdown-ff69b4?style=for-the-badge)](#)

</div>

---

## Tentang

Rancangan bot Discord untuk guild gaming: cari teman party, catat achievement, dan papan peringkat. Repo ini berisi spesifikasi perintah dan alur, bukan implementasi.

> Repo ini berisi **dokumentasi, ide, dan spesifikasi**. Implementasi kode menyusul
> (lihat roadmap) - jadi jangan berharap bisa langsung dijalankan.

## Rencana Fitur

- Party finder (`/party cari`) dengan role & jadwal
- Achievement & badge member
- Leaderboard aktivitas
- Panel admin (konfigurasi channel, role, event)

## Teknologi

`Spesifikasi · rencana: Python + discord.py`

## Cuplikan

```text
/party buat  game:[Monster Hunter] slot:4  waktu:[20:00 WIB]
/party gabung id:[A1B2]
/achievement lihat member:[@nama]
```

## 📸 Preview

![Preview Guild Hall Bot](docs/preview-guild-hall-bot.png)

<sub>Keluaran nyata dari `ls -R src` & `python src/party_finder.py`.</sub>

## Roadmap

- [ ] Daftar slash command lengkap
- [ ] Skema database (member, party, achievement)
- [ ] Prototipe command dasar

## Kontribusi

Ide, koreksi, atau contoh data sangat welcome - lihat [CONTRIBUTING.md](CONTRIBUTING.md).

## Lisensi

[MIT](LICENSE) © 2026 Muhammad Arfan Jordan Nalole
