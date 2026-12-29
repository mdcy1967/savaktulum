from config import SITE_ADI, YAZAR, YIL

MENULER = [
    ("index.html", "Ana Sayfa"),
    ("peynir.html", "Şavak Tulum Peyniri"),
    ("kilim.html", "Şavak Kilimi"),
]


def sayfa_olustur(baslik: str, aktif_dosya: str, icerik: str) -> str:
    baglantilar = []
    for dosya, etiket in MENULER:
        sinif = ' class="aktif"' if dosya == aktif_dosya else ""
        baglantilar.append(f'<a href="{dosya}"{sinif}>{etiket}</a>')

    nav_html = "\n            ".join(baglantilar)

    return f"""<!DOCTYPE html>
<html lang="tr">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{baslik}</title>
    <link rel="stylesheet" href="style.css">
</head>
<body>
    <header>
        <h1>{SITE_ADI}</h1>
        <nav>
            {nav_html}
        </nav>
    </header>
    <main class="container">
        {icerik}
    </main>
    <footer>
        <p>&copy; {YIL} {SITE_ADI} | Hazırlayan: {YAZAR}</p>
    </footer>
</body>
</html>
"""