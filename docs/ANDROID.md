# Android app

- **Setup:** plain Java WebView, `applicationId uz.matqalqon.app`, minSdk 24, compileSdk 34, AGP 8.5.2, Gradle 8.9.
- **Loads:** `file:///android_asset/www/index.html`, written by `python3 build/build_android.py` (generated, not committed; the `Build APK` workflow runs it before Gradle). three.js and the app module are bundled into one classic script with esbuild, because WebView cannot load ES modules from `file://`. Fonts and KaTeX are local.
- **JS bridge `Android`:**
  - `copy(text)`: clipboard, for providers without `?q=`;
  - `speak(text, lang)` / `stopSpeak()`: TextToSpeech;
  - `listen(lang)`: speech dialog, result in `window.__voiceResult(text)`.
- **Links and file input:** external http(s) links open in the phone's browser or apps. The `<input type=file>` uses `onShowFileChooser`, which offers camera or gallery.
- **Back button:** closes the AI sheet or lesson first.
- **Landscape:** the activity starts in landscape (`android:screenOrientation="sensorLandscape"`; either side up), as the owner asked (2026-12-19): the drawing and the text sit side by side, as on a computer.
- **Accounts:** Google does not allow sign-in inside a WebView, so the app's `login.html` shows a link to the website instead of the Google button. Progress in the app is kept on the phone. Topic locks are still read from Supabase when `settings/config.js` is filled in.
- **Build:** run the GitHub Actions workflow `Build APK` (debug APK artifact), or open `android/` in Android Studio.
- **Never built yet:** it was written in an environment without the Android SDK. Expect to fix small compile issues on the first CI run, especially in the voice bridge.
- **Release:** create a keystore, store it in GitHub Secrets, add `signingConfigs` and use `assembleRelease`. Keep the keystore out of git.
- **Icon:** `tools/icon/icon.svg` (shield mascot with a gold ∫), exported to the `mipmap-*` folders.
