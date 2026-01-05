
# Lov slov – češtinářská hra (QR + tablet)

Tato složka obsahuje kompletní online hru pro žáky 2. stupně. Hra má 4 stanoviště a závěrečnou tajenku. Každé stanoviště je samostatná webová stránka s interaktivní kontrolou.

## Obsah složky
- `index.html` – startovní stránka s vysvětlením a odkazy na stanoviště.
- `stanoviste1.html` – Pravopis: vyber správně (heslo: **BEZ**).
- `stanoviste2.html` – Slovní druhy (heslo: **PRÁCE**).
- `stanoviste3.html` – Synonyma (heslo: **NEJSOU**).
- `stanoviste4.html` – Sestav větu (heslo: **KOLÁČE**).
- `tajenka.html` – ověření přísloví „Bez práce nejsou koláče“.
- `styles.css` – jednotné stylování.
- `qr-codes.html` – stránka pro **generování QR kódů** k tisku. Zadejte BASE URL a vytiskněte.
- `qr/` – (volitelně) generované PNG QR kódy, pokud použijete `make_qr.py`.
- `make_qr.py` – jednoduchý skript pro vytvoření PNG QR obrazů s finálními URL.
- `README.md` – tento soubor.

## Jak hru publikovat online
1. Nahrajte složku **lov-slov** beze změny struktury na vámi používané úložiště:
   - **SharePoint/OneDrive**: Knihovna dokumentů (zapněte „Otevřít v prohlížeči“ pro HTML).
   - **Google Drive** (přes Web server add-on nebo Google Sites vkládáním).
   - **GitHub Pages / Netlify / Vercel**: stačí nahrát složku a nasměrovat na `index.html`.
2. Získejte URL, kde je dostupný `index.html` (např. `https://skola.cz/aktivity/lov-slov/index.html`).
3. Otevřete `qr-codes.html`, zadejte **základní URL** bez koncového lomítka (např. `https://skola.cz/aktivity/lov-slov`) a klikněte na **Vygenerovat QR**. Pak stránku vytiskněte.
   - Alternativa: spusťte `make_qr.py` lokálně a nechte vygenerovat PNG QR kódy s finálními URL.

## Tipy k realizaci ve třídě
- Rozmístěte QR kódy po třídě nebo chodbě. Každý tým má tablet/telefon.
- Nechte týmy zapisovat hesla do sešitu nebo do sdíleného dokumentu.
- Můžete nastavit postupnost: na každém stanovišti po splnění ukázat odkaz na další (odkaz lze dopsat do karty QR nebo slovně).

## Změny a úpravy
- Úlohy jsou editovatelné – otevřete HTML soubory v libovolném editoru.
- Barvy, vzhled i texty upravíte v `styles.css`.
- Pokud chcete jiné přísloví, změňte hesla na jednotlivých stránkách a logiku na `tajenka.html`.

Hodně zábavy! 🎉
