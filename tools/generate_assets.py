"""
CI build sirasinda calisir; assets/icons klasorlerine placeholder PNG
uretir. Oyunun kendisi bu dosyalara bagimli degildir (her sey pygame
sekilleriyle ciziliyor), bu script sadece paylasilabilir gorsel/ikon
uretmek icindir. Pillow gerektirir (sadece CI/gelistirme ortaminda).
"""
from pathlib import Path

from PIL import Image, ImageDraw

BASE = Path(__file__).resolve().parent.parent

TARGETS = {
    "assets/icon.png": (128, 128, (255, 210, 0)),
    "icons/player.png": (64, 64, (60, 90, 200)),
    "icons/gate_add.png": (64, 64, (200, 40, 40)),
    "icons/gate_sub.png": (64, 64, (139, 94, 60)),
    "icons/gate_jail.png": (64, 64, (90, 90, 90)),
    "icons/gate_reset.png": (64, 64, (255, 200, 40)),
    "icons/gate_random.png": (64, 64, (255, 105, 180)),
}


def main() -> None:
    created = []
    for rel_path, (w, h, color) in TARGETS.items():
        path = BASE / rel_path
        path.parent.mkdir(parents=True, exist_ok=True)
        if path.exists():
            continue
        img = Image.new("RGBA", (w, h), color + (255,))
        draw = ImageDraw.Draw(img)
        draw.ellipse((4, 4, w - 4, h - 4), outline=(0, 0, 0, 255), width=3)
        img.save(path)
        created.append(str(path.relative_to(BASE)))

    if created:
        print("Olusturulan placeholder gorseller:")
        for item in created:
            print(f" - {item}")
    else:
        print("Tum placeholder gorseller zaten mevcut.")


if __name__ == "__main__":
    main()
