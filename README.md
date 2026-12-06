# Kistenkammer

Pixel-Lootbox-Incremental als einzelne HTML-Datei.

- `game/index.html` – PC-Version
- `game/mobile/build_mobile.py` – baut daraus die Handyversion (`python3 game/mobile/build_mobile.py`)
- `app/` – iOS-Hülle (Capacitor). `app/www/index.html` ist die Handyversion mit eingebetteten Schriften (offline).
- `.github/workflows/ios.yml` – baut auf einem Mac in der Cloud eine **unsignierte** `Kistenkammer.ipa`
  (Actions → „iOS-App bauen“ → Artefakt `Kistenkammer-ipa`).

## Aufs iPhone installieren (Windows, ohne Mac)
1. `Kistenkammer-ipa` aus dem letzten Actions-Lauf herunterladen und entpacken.
2. Sideloadly installieren, iPhone per Kabel anschließen, iTunes/Apple-Geräte-App muss installiert sein.
3. `.ipa` in Sideloadly ziehen, Apple-ID eingeben, Start.
4. Am iPhone: Einstellungen → Allgemein → VPN und Geräteverwaltung → der eigenen Apple-ID vertrauen. Ab iOS 16 zusätzlich den Entwicklermodus einschalten.
5. Mit kostenloser Apple-ID läuft die App 7 Tage, danach einfach erneut mit Sideloadly aufspielen.
