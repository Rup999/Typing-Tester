<p align="center">
  <img src="icon.png" alt="Typing Tester App Icon" width="140" />
</p>

<h1 align="center">Typing Tester</h1>

<p align="center">
  <strong>A 100% offline, Material 3 Expressive typing practice app for Windows and Android</strong><br />
  Built for Indian central &amp; state government exam aspirants (SSC CGL, CHSL, Stenographer, State Clerk &amp; DEST).
</p>

<p align="center">
  <a href="https://github.com/Rup999/Typing-Tester/releases/latest">
    <strong>⬇️ Download Latest App (Android APK &amp; Windows EXE)</strong>
  </a>
  &nbsp;&nbsp;|&nbsp;&nbsp;
  <a href="https://rup999.github.io/Typing-Tester/www/">
    <strong>🌐 Open Web App</strong>
  </a>
  &nbsp;&nbsp;|&nbsp;&nbsp;
  <a href="https://github.com/Rup999/Typing-Tester">
    <strong>💻 View Source Code on GitHub</strong>
  </a>
</p>

---

## Android Screenshots

<p align="center">
  <img src="SS.jpg" alt="Android Screenshot 1" width="220" />
  <img src="SS%20(1).jpg" alt="Android Screenshot 2" width="220" />
  <img src="SS%20(2).jpg" alt="Android Screenshot 3" width="220" />
</p>
<p align="center">
  <img src="SS%20(3).jpg" alt="Android Screenshot 4" width="220" />
  <img src="SS%20(4).jpg" alt="Android Screenshot 5" width="220" />
  <img src="SS%20(5).jpg" alt="Android Screenshot 6" width="220" />
</p>

## Windows Screenshots

<p align="center">
  <img src="SSW.png" alt="Windows Screenshot 1" width="420" />
  <img src="SSW%20(1).png" alt="Windows Screenshot 2" width="420" />
</p>
<p align="center">
  <img src="SSW%20(2).png" alt="Windows Screenshot 3" width="420" />
  <img src="SSW%20(3).png" alt="Windows Screenshot 4" width="420" />
</p>
<p align="center">
  <img src="SSW%20(4).png" alt="Windows Screenshot 5" width="420" />
  <img src="SSW%20(5).png" alt="Windows Screenshot 6" width="420" />
</p>

---

## Features
- **285 Built-in Passages:** 95 Easy, 95 Moderate, and 95 Hard passages (35 short drills + 60 multi-paragraph passages per difficulty).
- **4-Step Guided Flow:** Home → Difficulty Passage Picker → Timer Setup → Focused Typing Test (timer starts strictly when an alphabet key `A-Z` is pressed).
- **Custom Timer & Exam Mode:** Presets (`No Limit`, `1m`, `5m`, `10m`, `15m DEST`), custom Hours/Minutes timer, and Lock Backspace toggle.
- **Custom Passage Import:** Import `.txt`, `.docx`, or standard text-based `.pdf` files offline, or paste your own text.
- **Physical Keyboard Detection:** Detects USB OTG / Bluetooth keyboards on Android, suppresses the virtual keyboard while showing a bottom toggle icon, and opens the on-screen keyboard automatically when no physical keyboard is attached.
- **Material 3 Expressive UI:** Light / Dark / System themes, global App Text Size, independent Typing Font Size, adaptive portrait & landscape layouts for mobile and tablet, and native Android back gesture support.
- **100% Offline & Private:** Zero external CDNs; test history and imported passages are stored locally on your device (`localStorage`) with CSV export.


## How to Build the Offline Android APK From Source

All Android build files are already extracted inside the **`Android  App Building Items`** folder of this repository:

- `Android  App Building Items/capacitor.config.json` — Capacitor app configuration
- `Android  App Building Items/package.json` — Capacitor 6 dependencies (including `@capacitor/app`)
- `Android  App Building Items/privacy-policy.html` — Offline privacy policy page
- `Android  App Building Items/www/index.html` — Complete self-contained offline app (HTML, inline Material 3 CSS, 285 passages, and JS)
- `Android  App Building Items/www/manifest.json` — Web/PWA manifest
- `Android  App Building Items/www/icon-192.png` & `Android  App Building Items/www/icon-512.png` — App icons

### Prerequisites
1. Install **[Node.js (LTS)](https://nodejs.org)** (keep all default installer options).
2. Install **[Android Studio](https://developer.android.com/studio)** and complete its first-time **Standard** setup wizard so the Android SDK is downloaded.

### Step 1: Download the Repository & Open the Android Folder
Clone this repository (or click **Code → Download ZIP** and extract it), then open a terminal inside the **`Android  App Building Items`** folder:

```bash
git clone [https://github.com/Rup999/Typing-Tester.git](https://github.com/Rup999/Typing-Tester.git)
cd "Typing-Tester/Android  App Building Items"
```

### Step 2: Install Dependencies & Create the Android Project
Run these commands inside the **`Android  App Building Items`** folder:

```bash
npm install
npx cap add android
npx cap sync
npx cap open android
```

### Step 3: Wait for Gradle Sync (Use JDK 17 if Prompted)
1. Wait 2–5 minutes for Android Studio's bottom **Gradle Sync** progress bar to finish.
2. If you see an **"Incompatible Gradle JVM version"** error, click **`Change Gradle JDK configuration`**, open the **Gradle JDK** dropdown → **`Download JDK...`**, select **Version 17**, click **Download → OK**, and re-sync.

### Step 4: Set the Custom App Icon
1. In Android Studio's left sidebar (**Android** view), expand **`app`** and right-click **`res`** → **New → Image Asset**.
2. Set **Icon Type** to **Launcher Icons (Adaptive and Legacy)**.
3. Next to **Path**, select **`Android  App Building Items/www/icon-512.png`**, adjust the **Resize** slider if needed, and click **Next → Finish**.

### Step 5: Generate the `.apk` File
1. In the top menu bar, click **Build → Generate App Bundles or APKs → Generate APKs** *(or **Build → Build Bundle(s) / APK(s) → Build APK(s)** in older Android Studio versions)*.
2. Wait 1–2 minutes until the bottom-right notification confirms the APK is generated, then click **`locate`** to find **`app-debug.apk`** (located at `Android  App Building Items/android/app/build/outputs/apk/debug/app-debug.apk`).
3. Transfer `app-debug.apk` to your Android phone or tablet, allow **Install unknown apps** if prompted, and tap **Install**.

*(For Google Play Store releases, use **Build → Generate Signed App Bundle or APK → Android App Bundle** to create a signed `app-release.aab`.)*



## Build the Windows Desktop App (EXE / Setup.exe)
All Windows source files are inside the `windows/` folder (`typing_app.py`, `passages.json`, `typing_tester.ico`, `typing_tester.manifest`, `Typing_Tester_Installer.iss`, `build_setup_exe.bat`, and `requirements.txt`).

Prerequisites: [Python 3.10+](https://www.python.org/downloads/) (check **"Add python.exe to PATH"** during setup) and [Inno Setup 6](https://jrsoftware.org/isdl.php) (optional, for building `Typing_Tester_Setup.exe`).

```bash
git clone [https://github.com/Rup999/Typing-Tester.git](https://github.com/Rup999/Typing-Tester.git)
cd Typing-Tester/windows
python -m pip install -r requirements.txt
```

### Run Directly from Source
```bash
python typing_app.py
```

### Build Standalone `.exe` & `Setup.exe` from Scratch

**Option A — One-Click Build (Recommended):**
1. Open the `windows` folder and double-click `build_setup_exe.bat` (or run `build_setup_exe.bat` in Command Prompt).
2. Your standalone app will be created at `windows/dist/Typing_Tester.exe` and the setup installer at `windows/installer_output/Typing_Tester_Setup.exe`.

**Option B — Manual Build Commands:**
```cmd
python -m PyInstaller --noconfirm --onefile --windowed ^
  --icon="typing_tester.ico" ^
  --manifest="typing_tester.manifest" ^
  --add-data "passages.json;." ^
  --add-data "typing_tester.ico;." ^
  --name "Typing_Tester" ^
  typing_app.py
```
1. Find the compiled app at `windows/dist/Typing_Tester.exe`.
2. To create the setup wizard, open `windows/Typing_Tester_Installer.iss` in **Inno Setup Compiler** and press `Ctrl + F9` — the installer will be generated at `windows/installer_output/Typing_Tester_Setup.exe`.



## Contributing
Contributions, bug reports, and new practice passages are welcome! See [CONTRIBUTING.md](CONTRIBUTING.md) to get started.

## License
This project is open source and licensed under the [MIT License](LICENSE).
