# NumberHunt: Devil Tower

Seritler arasinda kayarak kapilardan gecen, sayini biriktirip HEDEF'e
ulasarak seytani yenmeye calistigin, Pydroid 3 uyumlu 2D pygame-ce oyunu.

## Ozellikler

- 3 seritli, dokunmatik kontrollu kosu
- Kapi tipleri: `50 GERI`, `50 ILERI`, `HAPIS 2SN`, `SIFIRLA`, `+2/-2`
- HEDEF sayisina ulasinca WIN, can bitince LOSE
- Tum gorseller pygame ile ciziliyor; harici gorsel dosyasi gerekmiyor
- `config.json` ile hiz, hedef skor, can sayisi gibi degerler ayarlanabilir

## Kurulum

### Pydroid 3 (Android)

1. Bu klasoru (veya indirdigin `Game.zip`'i) telefonuna aktar, ZIP'i cikart.
2. Pydroid 3'u ac, sag ustten "Klasor Ac" ile bu klasoru sec.
3. Pydroid 3 icindeki Terminal veya Pip bolumunden:
   ```
   pip install -r requirements.txt
   ```
4. `main.py` dosyasini ac ve calistir (Play tusu).

### Windows

```
pip install -r requirements.txt
python main.py
```

### Linux

```
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python main.py
```

## Calistirma

```
python main.py
```

- Sol yariya dokun / Sol ok tusu: sola gec
- Sag yariya dokun / Sag ok tusu: saga gec
- Bosluk: menude baslat, bitis ekraninda tekrar dene

## Sorun Giderme

| Sorun | Cozum |
|---|---|
| `ModuleNotFoundError: pygame` | `pip install -r requirements.txt` komutunu tekrar calistir |
| Pydroid 3'te siyah ekran | Pydroid 3'u guncelle, Pygame SDL2 destekli surumu kullan |
| Ekran cok kucuk/buyuk | `config.json` icindeki `screen_width` / `screen_height` degerlerini degistir |
| Oyun cok hizli/yavas | `config.json` icindeki `start_speed` ve `max_speed` degerlerini ayarla |

## Sik Sorulan Sorular

**Harici resim/ses dosyasi eklemem gerekiyor mu?**
Hayir, oyun tamamen pygame ciktisiyla (sekil + yazi) calisir. `assets/`,
`icons/` gibi klasorler ileride gercek gorsel eklemek istersen hazir
tutulmustur.

**Hedef skoru degistirebilir miyim?**
Evet, `config.json` icindeki `target_score` degerini degistir.

**Masaustunde de calisir mi?**
Evet, Windows ve Linux'ta `pygame-ce` kurulu oldugu surece calisir.

## Lisans

MIT - detaylar icin `LICENSE` dosyasina bak.
