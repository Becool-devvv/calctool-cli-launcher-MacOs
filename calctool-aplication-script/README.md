# 🚀 Platypus Configuration Guide — Ghostty App Launcher

With **Platypus**, you can wrap a Python script into a native macOS application (`.app`). To ensure **Ghostty** launches directly without extra black output windows or lingering background processes, configure the settings exactly as shown below.

---

## 🖥️ Visual Overview of the Platypus Window

Set up the main Platypus window as follows:

> ### 🖼️ Platypus Main Window
> * **App Name:** `Calctool-cli`
> * **Script Type:** `Python` ▾ (`/usr/bin/python3`)
> * **Script Path:** `/path/to/your_script.py`
> * **Interface:** `None` ▾
>
> **Options:**
> * [ ] Accept dropped items
> * [ ] Remain running after execution
> * [ ] Run with root privileges
> * [ ] Run in background
>
> **[ Create App ]**

---

## ⚙️ Setting Breakdown

### 1. Basic Details & Interface
* **App Name (`Calctool-cli`)**  
  The name displayed in Spotlight (`Cmd + Space`) and your *Applications* folder.
* **Script Type (`Python` — `/usr/bin/python3`)**  
  Tells macOS which interpreter should execute the script. If you use a Homebrew-installed Python version, set this path to `/opt/homebrew/bin/python3`.
* **Script Path**  
  Click **Select Script** (or drag and drop your `.py` file into the window) to link your launcher script.
* **Interface (`None`)** *(Crucial!)*  
  Defaults to `Text Window`. Setting this to **`None`** prevents Platypus from opening a separate, empty black console window alongside Ghostty.
* **App Icon** *(Optional)*  
  Drag an `.icns` file or `.png` image onto the icon box in the top-left corner to give your app a custom look.

---

### 2. The Four Checkboxes (Options)

| Option | Status | Why this setting? |
| :--- | :---: | :--- |
| **Accept dropped items** | ❌ Off | The app does not need to receive files via drag-and-drop. |
| **Remain running after execution** | ❌ Off | **Important:** ensures the launcher app exits immediately once Ghostty closes. |
| **Run with root privileges** | ❌ Off | Administrator permissions are not needed and would trigger a password prompt on every launch. |
| **Run in background** | ❌ Off | Kept unchecked per your preference; the launcher exits automatically right after Ghostty closes. |

---

## 📦 Building & Saving the App

1. Click the **Create App** button in the bottom-right corner.
2. Navigate to your **Applications** folder (`/Applications`).
3. Click **Save** (choose **Replace** if you are updating an existing version).

> **💡 Tip for future edits:** If you modify your `.py` script later, open Platypus and click **Create App** again to rebuild the `.app` with your changes (unless you checked *Create symbolic link to script* when saving).
