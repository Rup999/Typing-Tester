# Contributing to Typing Tester

Thank you for your interest in improving **Typing Tester**!

## Ways You Can Contribute
- **Report a bug:** Open a GitHub Issue describing your device, Android version, and what happened.
- **Suggest new exam passages:** Open an Issue or Pull Request with clean, original practice passages (Easy, Moderate, or Hard).
- **Improve the UI or features:** Fork this repository, edit `www/index.html`, test locally in a browser or Android Studio, and submit a Pull Request.

## Local Setup
1. Fork and clone this repository.
2. Open `www/index.html` directly in any browser to test changes immediately (100% offline, zero build step for web).
3. To build the Android APK/AAB:
   ```bash
   npm install
   npx cap add android
   npx cap sync
   npx cap open android
   ```
