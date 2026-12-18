package uz.matqalqon.app;

import android.app.Activity;
import android.content.ClipData;
import android.content.ClipboardManager;
import android.content.Context;
import android.content.Intent;
import android.net.Uri;
import android.os.Bundle;
import android.speech.RecognizerIntent;
import android.speech.tts.TextToSpeech;
import java.util.ArrayList;
import java.util.Locale;
import org.json.JSONObject;
import android.webkit.JavascriptInterface;
import android.webkit.ValueCallback;
import android.webkit.WebChromeClient;
import android.webkit.WebResourceRequest;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import android.widget.Toast;

public class MainActivity extends Activity {
    private WebView web;
    private ValueCallback<Uri[]> fileCb;
    private static final int PICK = 7, VOICE = 8;
    private TextToSpeech tts;
    private boolean ttsReady = false;

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        web = new WebView(this);
        setContentView(web);

        WebSettings s = web.getSettings();
        s.setJavaScriptEnabled(true);
        s.setDomStorageEnabled(true);          // progress (XP, streak) is saved in localStorage
        s.setSupportMultipleWindows(false);    // target=_blank links come through shouldOverrideUrlLoading
        s.setMediaPlaybackRequiresUserGesture(true);

        tts = new TextToSpeech(this, st -> ttsReady = (st == TextToSpeech.SUCCESS));
        web.addJavascriptInterface(new Bridge(), "Android");
        web.setWebViewClient(new WebViewClient() {
            @Override
            public boolean shouldOverrideUrlLoading(WebView view, WebResourceRequest req) {
                Uri u = req.getUrl();
                String scheme = u.getScheme();
                if ("http".equals(scheme) || "https".equals(scheme)) {
                    // AI links (ChatGPT, Claude, Gemini, ...) open in the student's own app or browser
                    try { startActivity(new Intent(Intent.ACTION_VIEW, u)); }
                    catch (Exception e) { Toast.makeText(MainActivity.this, "Brauzer topilmadi", Toast.LENGTH_SHORT).show(); }
                    return true;
                }
                return false;
            }
        });
        // photo button: open the camera / gallery chooser for <input type=file>
        web.setWebChromeClient(new WebChromeClient() {
            @Override
            public boolean onShowFileChooser(WebView v, ValueCallback<Uri[]> cb, FileChooserParams params) {
                if (fileCb != null) fileCb.onReceiveValue(null);
                fileCb = cb;
                try { startActivityForResult(params.createIntent(), PICK); }
                catch (Exception e) { fileCb = null; return false; }
                return true;
            }
        });
        if (savedInstanceState != null) web.restoreState(savedInstanceState);
        else web.loadUrl("file:///android_asset/www/index.html");
    }

    @Override
    protected void onActivityResult(int req, int res, Intent data) {
        super.onActivityResult(req, res, data);
        if (req == VOICE) {
            String said = "";
            if (res == RESULT_OK && data != null) {
                ArrayList<String> r = data.getStringArrayListExtra(RecognizerIntent.EXTRA_RESULTS);
                if (r != null && !r.isEmpty()) said = r.get(0);
            }
            web.evaluateJavascript("window.__voiceResult&&window.__voiceResult(" + JSONObject.quote(said) + ")", null);
            return;
        }
        if (req == PICK && fileCb != null) {
            fileCb.onReceiveValue(WebChromeClient.FileChooserParams.parseResult(res, data));
            fileCb = null;
        }
    }

    @Override
    protected void onDestroy() {
        if (tts != null) tts.shutdown();
        super.onDestroy();
    }

    @Override
    protected void onSaveInstanceState(Bundle out) {
        super.onSaveInstanceState(out);
        web.saveState(out);
    }

    @Override
    public void onBackPressed() {
        // Inside a lesson or the AI sheet, Back closes it; on the home screen, Back exits.
        web.evaluateJavascript(
            "(function(){var a=document.getElementById('ai');if(a&&a.style.display==='block'){a.style.display='none';return 1}" +
            "var l=document.getElementById('lesson');if(l&&l.style.display==='block'){document.getElementById('quit').click();return 1}return 0})()",
            v -> { if (!"1".equals(v)) finish(); });
    }

    class Bridge {
        // read text aloud in uz-UZ / ru-RU / en-US with the phone's text-to-speech engine
        @JavascriptInterface
        public void speak(String text, String lang) {
            runOnUiThread(() -> {
                if (!ttsReady) { Toast.makeText(MainActivity.this, "TTS", Toast.LENGTH_SHORT).show(); return; }
                int r = tts.setLanguage(Locale.forLanguageTag(lang));
                if (r == TextToSpeech.LANG_MISSING_DATA || r == TextToSpeech.LANG_NOT_SUPPORTED) {
                    Toast.makeText(MainActivity.this, "Ovoz paketi yo'q: " + lang + " (Sozlamalar → Matnni nutqqa)", Toast.LENGTH_LONG).show();
                    if (lang.startsWith("uz")) tts.setLanguage(new Locale("tr", "TR")); else return;
                }
                tts.speak(text, TextToSpeech.QUEUE_FLUSH, null, "mq");
            });
        }
        @JavascriptInterface
        public void stopSpeak() { runOnUiThread(() -> { if (tts != null) tts.stop(); }); }
        // ask a question by voice: Google speech recognition dialog, result goes back to JS
        @JavascriptInterface
        public void listen(String lang) {
            runOnUiThread(() -> {
                Intent i = new Intent(RecognizerIntent.ACTION_RECOGNIZE_SPEECH);
                i.putExtra(RecognizerIntent.EXTRA_LANGUAGE_MODEL, RecognizerIntent.LANGUAGE_MODEL_FREE_FORM);
                i.putExtra(RecognizerIntent.EXTRA_LANGUAGE, lang);
                try { startActivityForResult(i, VOICE); }
                catch (Exception e) { Toast.makeText(MainActivity.this, "Ovozli kiritish topilmadi", Toast.LENGTH_SHORT).show(); }
            });
        }
        @JavascriptInterface
        public void copy(String text) {
            runOnUiThread(() -> {
                ClipboardManager cm = (ClipboardManager) getSystemService(Context.CLIPBOARD_SERVICE);
                cm.setPrimaryClip(ClipData.newPlainText("MatQalqon", text));
                Toast.makeText(MainActivity.this, "Savol nusxalandi", Toast.LENGTH_SHORT).show();
            });
        }
    }
}
