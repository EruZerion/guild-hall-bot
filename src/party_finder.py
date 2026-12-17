"""Model sederhana party finder untuk bot Discord komunitas gaming."""
from dataclasses import dataclass, field
from datetime import datetime


@dataclass
class Member:
    user_id: int
    nama: str
    peran: str = "anggota"


@dataclass
class Party:
    kode: str
    game: str
    jadwal: datetime
    kapasitas: int = 4
    anggota: list[Member] = field(default_factory=list)

    @property
    def sisa_slot(self) -> int:
        return self.kapasitas - len(self.anggota)

    def gabung(self, member: Member) -> str:
        if self.sisa_slot <= 0:
            return "Party sudah penuh."
        if any(a.user_id == member.user_id for a in self.anggota):
            return f"{member.nama} sudah ada di party ini."
        self.anggota.append(member)
        return f"{member.nama} masuk party {self.kode} ({len(self.anggota)}/{self.kapasitas})."

    def keluar(self, user_id: int) -> str:
        before = len(self.anggota)
        self.anggota = [a for a in self.anggota if a.user_id != user_id]
        return "Keluar dari party." if len(self.anggota) < before else "Kamu bukan anggota party ini."

    def ringkas(self) -> str:
        isi = ", ".join(f"{a.nama} ({a.peran})" for a in self.anggota) or "kosong"
        return (
            f"[{self.kode}] {self.game} · {self.jadwal:%d %b %H:%M} · "
            f"{len(self.anggota)}/{self.kapasitas} → {isi}"
        )


if __name__ == "__main__":
    party = Party("A1B2", "Monster Hunter", datetime(2026, 12, 18, 20, 0))
    print(party.gabung(Member(1, "Arfan", "hunter")))
    print(party.gabung(Member(2, "Catur", "support")))
    print(party.gabung(Member(1, "Arfan")))
    print(party.ringkas())
