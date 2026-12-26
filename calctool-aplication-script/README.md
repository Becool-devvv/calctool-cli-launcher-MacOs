# 🚀 Platypus Configuratiegids — Ghostty App Launcher

Met **Platypus** verpak je een Python-script tot een volwaardige macOS-applicatie (`.app`). Om ervoor te zorgen dat **Ghostty** direct opstart zonder extra zwarte schermpjes of dubbel icoontje in je Dock, moet je de instellingen precies zoals hieronder configureren.

---

## 🖥️ Visueel overzicht van het Platypus-scherm

Stel het hoofdvenster van Platypus exact zo in:

> ### 🖼️ Platypus Hoofdscherm
>
> - **App Name:** `Calctool-cli`
> - **Script Type:** `Python` ▾ (`/usr/bin/python3`)
> - **Script Path:** `/pad/naar/jouw_script.py`
> - **Interface:** `None` ▾
>
> **Opties:**
>
> - [ ] Accept dropped items
> - [ ] Remain running after execution
> - [ ] Run with root privileges
> - [ ] Run in background
>
> **[ Create App ]**

---

## ⚙️ Uitleg per instelling

### 1. Basisgegevens & Interface

- **App Name (`Calctool-cli`)**  
  De naam zoals je de app terugvindt in Spotlight (`Cmd + Spatie`) en je map _Apps_.
- **Script Type (`Python` — `/usr/bin/python3`)**  
  Vertelt macOS welke interpreter het script moet uitvoeren. Gebruik je een eigen Python-versie via Homebrew, vul dan `/opt/homebrew/bin/python3` in.
- **Script Path**  
  Klik op **Select Script** (of sleep je `.py`-bestand in het venster) om het juiste bestand te koppelen.
- **Interface (`None`)** _(Cruciaal!)_  
  Staat standaard op `Text Window`. Door dit op **`None`** te zetten, voorkom je dat Platypus naast Ghostty een eigen, leeg zwart consolevenster opent.
- **App Icon** _(Optioneel)_  
  Sleep een `.icns`-bestand of `.png`-afbeelding op het icoonvakje linksboven om je app een herkenbaar uiterlijk te geven.

---

### 2. De vier selectievakjes (Opties)

| Optie                              | Status | Waarom deze keuze?                                                                     |
| :--------------------------------- | :----: | :------------------------------------------------------------------------------------- |
| **Accept dropped items**           | ❌ Uit | De app hoeft geen bestanden via drag-and-drop te ontvangen.                            |
| **Remain running after execution** | ❌ Uit | **Belangrijk:** zorgt dat de launcher-app direct zichzelf afsluit zodra Ghostty stopt. |
| **Run with root privileges**       | ❌ Uit | Beheerdersrechten zijn niet nodig en zouden elke keer om je wachtwoord vragen.         |
| **Run in background**              | ❌ Uit | Staat uit volgens jouw voorkeur; de launcher sluit direct af zodra Ghostty opent.      |

---

## 📦 App bouwen & opslaan

1. Klik rechtsonder op de knop **Create App**.
2. Navigeer naar je map **Apps** (`/Applications`).
3. Klik op **Save** (kies **Replace** als je een eerdere versie bijwerkt).

> **💡 Tip bij wijzigingen:** Pas je later iets aan in je `.py`-bestand? Klik dan in Platypus opnieuw op **Create App** om de wijziging in je `.app` te verwerken (tenzij je tijdens het opslaan de optie _Create symbolic link to script_ hebt aangevinkt).
