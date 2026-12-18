# MatQalqon — Android ilova

Ichida: o'yin (oflayn ishlaydi: KaTeX va Nunito shrifti ilova ichida), ilova ikonkasi, AI tugmasi
(ChatGPT, Claude, Gemini, Perplexity, DeepSeek, Grok ilovalarini savol bilan ochadi).

## APK olishning 2 yo'li

### A) GitHub orqali (kompyuter va Android Studio shart emas)
1. GitHub'da yangi repozitoriy yarating va shu papkadagi barcha fayllarni yuklang (.github papkasi bilan birga).
2. "Actions" bo'limida "Build APK" avtomatik ishga tushadi (~5 daqiqa).
3. Tugagach, ishga tushgan jarayonni oching → pastda "Artifacts" → MatQalqon-apk ni yuklab oling.
4. ZIP ichidagi app-debug.apk ni telefonga o'rnating ("Noma'lum manbalardan o'rnatish"ga ruxsat bering).

### B) Android Studio orqali
1. Android Studio'da File → Open → shu papkani tanlang.
2. Build → Build App Bundle(s) / APK(s) → Build APK(s).
3. Tayyor fayl: app/build/outputs/apk/debug/app-debug.apk
