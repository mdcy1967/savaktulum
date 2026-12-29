import shutil
import webbrowser
from pathlib import Path
from config import CIKTI_KLASORU
from pages import tum_sayfalari_getir
from styles import css_uret


def siteyi_derle() -> None:
    CIKTI_KLASORU.mkdir(parents=True, exist_ok=True)
    (CIKTI_KLASORU / "style.css").write_text(css_uret(), encoding="utf-8")

    for dosya_adi, icerik in tum_sayfalari_getir().items():
        (CIKTI_KLASORU / dosya_adi).write_text(icerik, encoding="utf-8")

    kaynak_img = Path(__file__).resolve().parent / "img"
    hedef_img = CIKTI_KLASORU / "img"
    if kaynak_img.is_dir():
        hedef_img.mkdir(parents=True, exist_ok=True)
        for gorsel in kaynak_img.iterdir():
            if gorsel.is_file():
                shutil.copy2(gorsel, hedef_img / gorsel.name)

    print(f"Tamam: {CIKTI_KLASORU}")


if __name__ == "__main__":
    siteyi_derle()
    webbrowser.open((CIKTI_KLASORU / "index.html").as_uri())