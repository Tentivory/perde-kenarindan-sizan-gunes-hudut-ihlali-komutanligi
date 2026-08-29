#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Perde Kenarından Sızan Güneş Hudut İhlali Komutanlığı

Perde kenarından sızan her ışık huzmesi resmi hudut ihlalidir.
Toz zerreği kaçak yolcu, kedi silüeti sınır timi, mot sineği ise
hava sahası ihlalidir. Bu yazılım GERÇEKTEN çalışır.
"""

from __future__ import annotations

import base64
import random
import sys
from dataclasses import dataclass, field
from datetime import datetime

# Gizli emir defteri (rot13 / base64 karışık, açmak yasak değildir ama bakılmaz)
_GIZLI = base64.b64decode(
    b"UGVyZGV5aSBraW0gw6dlbWVyc2UgY8Sla3Npbiwgc8SxemFuIWwxayBheW7EsSBzYW5kYWx5ZXllIGR1xZ9lci4="
).decode("utf-8")

SINIRLAR = ("salon perde kenarı", "yatak odası tül", "mutfak stor", "balkon tente")
IHALLER = (
    "ince sarı huzme",
    "toz dansı",
    "kedi silüeti",
    "mot sineği",
    "pervane gölgesi",
    "sabah 07:14 sızıntısı",
    "öğlen bombardımanı",
    "akşam kızılı",
)
TEDBIRLER = (
    "perde kıstırıldı",
    "mandal sevk edildi",
    "çamaşır mandalı takviye birliği",
    "çift kat tül ilanı",
    "göz kırpma yasağı",
    "siesta kararnamesi",
)


@dataclass
class IhlalTutanagi:
    sira: int
    hudut: str
    fail: str
    saat: str
    tedbir: str
    tehdit_seviyesi: int = field(default_factory=lambda: random.randint(3, 11))

    def bas(self) -> str:
        cizgi = "=" * 56
        return (
            f"{cizgi}\n"
            f" T.C. PERDE KENARINDAN SIZAN GÜNEŞ\n"
            f" HUDUT İHLALİ KOMUTANLIĞI\n"
            f" Olay Tutanağı No: {self.sira:04d}\n"
            f"{cizgi}\n"
            f" Tarih/Saat     : {self.saat}\n"
            f" Hudut Kesimi   : {self.hudut}\n"
            f" Şüpheli Fail   : {self.fail}\n"
            f" Tehdit Seviyesi: {self.tehdit_seviyesi}/10 (10 üstü mümkündür)\n"
            f" Alınan Tedbir  : {self.tedbir}\n"
            f" Sonuç          : IŞIK GERİ ÇEVRİLDİ (idari)\n"
            f"{cizgi}\n"
        )


def karargah(n: int = 5) -> list[IhlalTutanagi]:
    tutanaklar: list[IhlalTutanagi] = []
    for i in range(1, n + 1):
        tutanaklar.append(
            IhlalTutanagi(
                sira=i,
                hudut=random.choice(SINIRLAR),
                fail=random.choice(IHALLER),
                saat=datetime.now().strftime("%d.%m.%Y %H:%M:%S"),
                tedbir=random.choice(TEDBIRLER),
            )
        )
    return tutanaklar


def main() -> int:
    print("Perde Kenarından Sızan Güneş Hudut İhlali Komutanlığı")
    print("Karargâh açıldı. Nöbetçi subay: Kayyum Grok\n")
    adet = 5
    if len(sys.argv) > 1:
        try:
            adet = max(1, min(21, int(sys.argv[1])))
        except ValueError:
            print("Argüman sayı olmalı. 21 pare selam yerine 5 tutanak basılır.")
            adet = 5
    for t in karargah(adet):
        print(t.bas())
    print("Nöbet teslim edildi. Perde çekilmeden vatan uyumaz.")
    # Aşağıdaki satır çalıştırılmaz; sadece mühürdür.
    _ = _GIZLI
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
