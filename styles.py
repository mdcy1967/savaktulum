from config import RENKLER


def css_uret() -> str:
    return f"""* {{
    margin: 0;
    padding: 0;
    box-sizing: border-box;
    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
}}

body {{
    background-color: {RENKLER["arka_plan"]};
    color: {RENKLER["metin"]};
    line-height: 1.65;
}}

header {{
    background-color: {RENKLER["ana_renk"]};
    color: #fff;
    padding: 1.5rem 1rem;
    text-align: center;
    border-bottom: 5px solid {RENKLER["vurgu"]};
}}

header h1 {{
    font-size: 2rem;
    margin-bottom: 0.5rem;
}}

nav a {{
    color: {RENKLER["kart_zemin"]};
    text-decoration: none;
    margin: 0 12px;
    font-weight: bold;
    padding: 6px 12px;
    border-radius: 5px;
    display: inline-block;
}}

nav a:hover,
nav a.aktif {{
    background-color: {RENKLER["vurgu"]};
    color: {RENKLER["koyu_vurgu"]};
}}

.container {{
    max-width: 900px;
    margin: 30px auto;
    padding: 25px;
    background-color: {RENKLER["kutu_zemin"]};
    border-radius: 8px;
    box-shadow: 0 4px 10px rgba(0, 0, 0, 0.08);
}}
.sayfa-gorsel {{
    display: block;
    width: 100%;
    max-width: 760px;
    height: 320px;
    object-fit: cover;
    object-position: center;
    border-radius: 8px;
    margin: 14px auto 20px;
    border: 2px solid {RENKLER["kart_kenar"]};
}}
.container h2 {{
    color: {RENKLER["ana_renk"]};
    border-bottom: 2px solid {RENKLER["vurgu"]};
    padding-bottom: 8px;
    margin-bottom: 15px;
}}

.container h3 {{
    color: {RENKLER["metin"]};
    margin-top: 20px;
    margin-bottom: 10px;
}}

.container p,
.container ul {{
    margin-bottom: 15px;
}}

.container ul {{
    margin-left: 24px;
}}

.kartlar {{
    display: flex;
    gap: 20px;
    flex-wrap: wrap;
    margin-top: 20px;
}}

.kart {{
    flex: 1;
    min-width: 240px;
    background-color: {RENKLER["kart_zemin"]};
    border: 1px solid {RENKLER["kart_kenar"]};
    border-top: 4px solid {RENKLER["ana_renk"]};
    padding: 20px;
    border-radius: 6px;
}}

.buton {{
    display: inline-block;
    margin-top: 10px;
    padding: 8px 16px;
    background-color: {RENKLER["ana_renk"]};
    color: #fff;
    text-decoration: none;
    border-radius: 5px;
    font-weight: bold;
}}

.buton:hover {{
    background-color: {RENKLER["vurgu"]};
    color: {RENKLER["koyu_vurgu"]};
}}

footer {{
    text-align: center;
    padding: 15px;
    background-color: {RENKLER["metin"]};
    color: {RENKLER["arka_plan"]};
    margin-top: 40px;
    font-size: 0.9rem;
}}
"""