# Offline Android copy: local fonts, local KaTeX, three.js bundled into a classic script (WebView file:// cannot load ES modules)
import re, os, shutil, subprocess
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); TMP = os.path.join(ROOT, '.build')
WWW = os.path.join(ROOT, 'android', 'app', 'src', 'main', 'assets', 'www'); NM = os.path.join(ROOT, 'node_modules')
# fonts
os.makedirs(WWW + '/fonts', exist_ok=True)
faces = []
for fam, sub, ws in [('Outfit', 'latin', (400, 500, 600, 700, 800)), ('Outfit', 'latin-ext', (400, 500, 600, 700, 800)),
                     ('Nunito', 'latin', (500, 700, 800, 900)), ('Nunito', 'latin-ext', (500, 700, 800, 900)), ('Nunito', 'cyrillic', (500, 700, 800, 900))]:
    for w in ws:
        fn = f'{fam.lower()}-{sub}-{w}-normal.woff2'; src = f'{NM}/@fontsource/{fam.lower()}/files/{fn}'
        if os.path.exists(src): shutil.copy(src, f'{WWW}/fonts/{fn}'); faces.append(f"@font-face{{font-family:{fam};font-weight:{w};font-display:swap;src:url(fonts/{fn}) format('woff2')}}")
def page(name):
    t = open(os.path.join(ROOT, 'dist', name)).read()
    t = t.replace('<link rel="preconnect" href="https://fonts.googleapis.com">\n', '')
    t = re.sub(r'<link rel="stylesheet" href="https://fonts.googleapis.com/[^"]*">', '<style>' + ''.join(faces) + '</style>', t)
    t = t.replace('https://cdnjs.cloudflare.com/ajax/libs/KaTeX/0.16.9/', 'katex/')
    t = re.sub(r'<script type="importmap">.*?</script>\n?', '', t, flags=re.S)
    # bundle the module
    m = re.search(r'<script type="module">\n(.*?)\n</script>', t, flags=re.S)
    code = m.group(1).replace('<\\/', '</')
    os.makedirs(TMP, exist_ok=True); open(TMP + '/' + name + '.mjs', 'w').write(code)
    subprocess.run([NM + '/.bin/esbuild', TMP + '/' + name + '.mjs', '--bundle', '--format=iife', '--minify', '--target=chrome80',
                    '--outfile=' + TMP + '/' + name + '.js', '--log-level=warning'], check=True, cwd=ROOT)
    b = open(TMP + '/' + name + '.js').read().replace('</script', '<\\/script')
    t = t[:m.start()] + '<script>\n' + b + '\n</script>' + t[m.end():]
    open(WWW + '/' + name, 'w').write(t)
    print('apk', name, len(t))

for name in ('index.html', 'login.html', 'admin.html'):
    page(name)
shutil.copy(os.path.join(ROOT, 'config.js'), WWW + '/config.js')
print('fonts', len(faces))
