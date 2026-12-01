# Generator zvuku

Projekt prevadi text na rec a uklada zvuk ve formatu MP3. Obsahuje skript `text2hlas2mp3.py`, graficke rozhrani `tuner_ui.py` a skripty pro sestaveni instalatoru.

## Soubory

| Soubor | Ucel |
|---|---|
| `text2hlas2mp3.py` | CLI: `python text2hlas2mp3.py pohadka1.txt` vytvori `pohadka1.mp3` vedle skriptu. Podporuje intonacni znacky `[hluboky]`, `[otazka]`, `[krik]`, `[septani]`, `[povzdych]`. |
| `tuner_ui.py` | Graficka aplikace pro ladeni hlasu s zivym nahledem a ukladanim MP3/nastaveni. |
| `test_tuner_ui.py` | Test kopirovani stavu a zobrazeni dlouhych zprav. |
| [requirements.txt](requirements.txt) | Seznam runtime zavislosti a jejich pozadovanych verzi. |
| `install_deps.py` | Nainstaluje zavislosti z `requirements.txt` do aktualniho interpretu. |
| `build_installer.ps1` / `.bat` | Sestavi `dist\GeneratorZvuku\` pres PyInstaller a volitelne `installer_output\GeneratorZvukuSetup.exe` pres Inno Setup. Preferuje `.venv`, pokud existuje. |
| `GeneratorZvuku.spec` | PyInstaller spec pro `tuner_ui.py`. |
| `installer.iss` | Inno Setup skript. |
| `cleanup_invalid_pip_metadata.ps1` | Odstrani poskozene `~ip*` metadata v site-packages. |

## Instalace a spusteni

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe install_deps.py
.\.venv\Scripts\python.exe text2hlas2mp3.py pohadka1.txt
.\.venv\Scripts\python.exe tuner_ui.py
```

Prevod vyzaduje pripojeni k internetu. Pri chybe `403 Invalid response status` aktualizujte zavislosti prikazem `.\.venv\Scripts\python.exe install_deps.py`. Starsi zavislosti nemusi podporovat aktualni pripojeni ke sluzbe. Pro nainstalovanou aplikaci je po aktualizaci potreba znovu sestavit a nainstalovat instalator pomoci `build_installer.bat`; aktualizace Pythonu sama existujici EXE nezmeni.

Tlacitko **Kopirovat stav** vedle spodniho radku zkopiruje celou zpravu, i kdyz se nevejde do okna. Pred sdilenim zkontrolujte, zda zprava neobsahuje citlive udaje.

Test rozhrani lze spustit prikazem `.\.venv\Scripts\python.exe -m unittest test_tuner_ui`.

## Poznamky k implementaci

- Textove soubory se nacitaji v poradi `utf-8-sig`, `cp1250`, `latin-1`, takze BOM se do TTS nedostane.
- `STYLE_ECHO_GAIN_DB` v `text2hlas2mp3.py` je **utlum** echa: `0` = nejsilnejsi echo, `20+` = echo vypnute.
- Neznama nebo neuzavrena znacka v textu vypise varovani a text se precte stylem `normalni` (neuzavrena znacka doslova).
- CLI skript ma `main()` a lze ho importovat bez spusteni; docasne soubory se tvori v `tempfile.TemporaryDirectory` a po behu se smazou.
- `tuner_ui.py` spousti generovani atomicky (`_try_start_worker`), takze zivy nahled nespusti dve vlakna najednou; nacitani JSON nastaveni validuje typ a orezava hodnoty na rozsah slideru.
- `tuner_ui.py` zatim nepodporuje intonacni znacky; sdileni logiky s CLI do spolecneho modulu je mozny dalsi krok.
- PyInstaller spec ma `upx=False`, protoze UPX komprese nekterych DLL zpusobuje pady aplikace.
- `.gitignore` vylucuje `.venv/`, `build/`, `dist/`, `installer_output/` a `sign-zat-software.ps1` (podpisovy skript s Azure identifikatory nepatri do repozitare; tajemstvi predavejte promennou prostredi, ne v souboru).

## Pokyny pro agenty

Soubor `AGENTS.md` pozaduje aktualizaci tohoto README pri kazde zmene provedene agentem.
