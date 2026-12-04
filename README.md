# NORSOK – Android (telefon) + strona

Aplikacja NORSOK na telefon: zakładki Kraken • Binance • Trading 212, kategorie CRYPTO / ETF / CFD,
konta (utwórz / zaloguj / współdziel), automat z nauką bota i schematami, dźwignia na CFD,
skarbiec, sygnał dźwiękowy przy zysku, dziennik Kupiłem / Sprzedałem / Straciłem / Czekam.
Wersja oficjalna: na każdej zakładce (Kraken, Binance, Trading 212) przełącznik DEMO / LIVE. LIVE wysyła prawdziwe zlecenia z kluczy API – działa w aplikacji APK (w zwykłej przeglądarce giełdy blokują prywatne zapytania).

## Sposób 1 – aplikacja ze strony (najprościej, bez instalatora)
1. Wgraj wszystkie pliki tego folderu do repozytorium na GitHubie.
2. Settings → Pages → Source: „Deploy from a branch”, gałąź `main`, folder `/ (root)` → Save.
3. Na telefonie otwórz w Chrome `https://TWOJA-NAZWA.github.io/NAZWA-REPO/`
4. Menu ⋮ → **„Zainstaluj aplikację”** (albo „Dodaj do ekranu głównego”).
   Pojawi się ikona NORSOK – aplikacja otwiera się na pełnym ekranie i działa też bez internetu.

## Sposób 2 – plik APK
1. Zakładka **Actions → Buduj aplikację Android (APK) → Run workflow**
   (albo utwórz wydanie: Releases → Draft a new release → tag np. `v1.0.0` → Publish).
2. Po kilku minutach pobierz `NORSOK.apk` (sekcja *Artifacts* albo wydanie w *Releases*).
3. Na telefonie otwórz plik i pozwól na instalację z tego źródła („Nieznane źródła”).
   APK jest podpisany kluczem testowym (debug) – Android może pokazać ostrzeżenie, to normalne
   dla aplikacji spoza Sklepu Play.

## Konta
- **Utwórz konto** – login + hasło (hasło zapisane tylko jako skrót).
- **Współdziel konto** – 👥 Konto → „Kod konta” → skopiuj albo pobierz plik `.norsok`.
  Na innym telefonie / komputerze: „Wczytaj współdzielone konto”, wklej kod, wpisz hasło.
- **Gość** – bez hasła, dane tylko na tym urządzeniu.

## Wgrywanie na GitHub – ważne
Wgraj **całą zawartość** folderu (razem z podfolderami `.github`, `icons`, `android-icons`).
Najprościej: otwórz folder, zaznacz wszystko (Ctrl+A) i przeciągnij na stronę repozytorium
(*Add file → Upload files*). Jeśli podfoldery z ikonami nie przejdą, nic się nie stanie –
GitHub sam utworzy ikony z pliku `ikona_norsok.png` (musi być w repozytorium).


## Do wklejenia
Zobacz `JAK_WKLEIC.txt`. Wystarczą 2 pliki: `index.html` i `.github/workflows/build-android.yml` (treść w `WKLEJ_build-android.yml.txt`). Ikony budowanie zrobi samo.
