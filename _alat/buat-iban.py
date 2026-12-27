# Bangun ~/alih-aksara-iban/index.html dari halaman Jawa (mengikuti buat-iban.py)
# Aksara Iban (Dunging, Urup Iban) belum ada di Unicode: ditulis di Area Penggunaan Pribadi U+E1C0–U+E1FA
# dan ditampilkan dengan font Batang Ai.
import json, re, subprocess, html, os, math

SUMBER = os.path.join(os.path.dirname(__file__), '..', '..', 'alih-aksara-jawa', 'index.html')
TUJUAN = os.path.join(os.path.dirname(__file__), '..', 'index.html')
MESIN = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'transliterasi.js'))
LEBAR = json.load(open(os.path.join(os.path.dirname(__file__), 'lebar.json')))
s = open(SUMBER).read()
s = re.sub(r'((?:fonts/[\w.-]+\.woff2|transliterasi\.js))\?v=[0-9a-f]+', r'\1', s)   # buang penanda versi halaman Jawa (versi.py menambahkan milik sendiri)
# Buang bagian khusus Jawa (pangrangkep, tanda hiasan) yang ditandai JAWA-SAJA
s = re.sub(r'(?m)^[ \t]*(?:<!-- JAWA-SAJA -->.*?<!-- /JAWA-SAJA -->|/\* JAWA-SAJA \*/.*?/\* /JAWA-SAJA \*/)\n|<!-- JAWA-SAJA -->.*?<!-- /JAWA-SAJA -->|/\* JAWA-SAJA \*/.*?/\* /JAWA-SAJA \*/', '', s, flags=re.S)

def af(*teks):
    js = 'const K=require(%s);console.log(JSON.stringify(%s.map(t=>K.alihAksara(t))))' % (json.dumps(MESIN), json.dumps(list(teks)))
    return json.loads(subprocess.check_output(['node', '-e', js]))

def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:120])
    s = s.replace(a, b)

def potong(awal, akhir, baru, ikut_akhir=True):
    """Ganti dari awal sampai akhir (akhir ikut diganti bila ikut_akhir)."""
    global s
    i = s.index(awal); j = s.index(akhir, i)
    if ikut_akhir: j += len(akhir)
    s = s[:i] + baru + s[j:]

def lebar_em(t):
    return sum(LEBAR.get('%04X' % ord(c), 600) for c in t) / 1000

(SALAM, JUDUL, TERIMA, KATA_A, HURUF_A, VOKAL_A, RIMA_A, TANYA_A, GAMBAR_A) = af(
    'Selamat datai', 'Urup Iban', 'Terima kasih', 'Iban', 'Konsonan', 'Vokal', 'Rima', 'Tanya', 'Gambar')
C_PANTUN, C_IBAN, C_LENYAU, C_SURAT, C_SELAMAT, C_PEMACHA, C_SARAWAK, C_ENDA, C_RUMAH, C_MANOK = af(
    'Pantun', 'Iban', 'Lenyau', 'Surat', 'Selamat datai', 'pemacha', 'Sarawak', 'enda', 'rumah', 'manok')
KA = '\uE1D0'   # simbol a (segitiga), ikon merek
LANG = 'iba-Qaaa'
LANG_LATN = 'iba'
AKSEN, AKSEN_GELAP = '#9b2c1f', '#f19a7e'

# ---------------- Kepala dokumen ----------------
DESK = 'Ubah tulisan Latin ke aksara Iban (Dunging, Urup Iban) dari Sarawak secara langsung, lengkap dengan simbol rima dan uraian tiap simbol. Bisa sebaliknya, dan bisa dijadikan gambar. Gratis.'
DESK_LAMA = 'Ubah tulisan Latin ke aksara Jawa (hanacaraka) secara langsung, lengkap dengan pasangan, sandhangan, dan uraian tiap suku kata. Bisa sebaliknya, dan bisa dijadikan gambar. Gratis.'
s = s.replace(DESK_LAMA, DESK)
s = s.replace('Alih aksara Jawa · © 2026', 'Alih aksara Iban · © 2026')
rep('<title>Alih Aksara Jawa Online: Latin ke Aksara Jawa (Hanacaraka) dan Sebaliknya</title>',
    '<title>Alih Aksara Iban Online: Latin ke Aksara Iban (Dunging) dan Sebaliknya</title>')
s = s.replace('Alih Aksara Jawa: Latin ⇄ aksara Jawa dengan pasangan', 'Alih Aksara Iban: Latin ⇄ aksara Iban (Dunging) dari Sarawak')
s = s.replace('https://aksara.terus.in/jawa', 'https://aksara.terus.in/iban')
s = s.replace("'aksara.terus.in/jawa'", "'aksara.terus.in/iban'")
s = s.replace('aksara-jawa.png', 'aksara-iban.png')
rep('content="#efe5d6" media', 'content="#f0e4da" media')
rep('content="#1e1712" media', 'content="#1a100c" media')
rep('content="Alih aksara Jawa: tulisan ꦲꦏ꧀ꦱꦫ ꦗꦮ dan gambar keris"', 'content="Alih aksara Iban: tulisan aksara Iban pada kain pua kumbu"')
rep('<link rel="preload" href="fonts/NotoSansJavanese-Regular.woff2"', '<link rel="preload" href="fonts/BatangAi-Regular.woff2"')
potong('<meta name="claude:search" content="', '">',
       '<meta name="claude:search" content="Alat alih aksara Latin ke aksara Iban (Dunging, Urup Iban) dari Sarawak dan sebaliknya. Aksara Iban diciptakan Dunging anak Gunggu pada 1947 dan disederhanakan menjadi 59 simbol pada 1962: 16 konsonan serta simbol vokal dan rima. Aksara ini belum ada di Unicode, jadi ditulis di Area Penggunaan Pribadi dan ditampilkan dengan font Batang Ai buatan sendiri. Ada uraian tiap simbol, editor gambar, serta kata-kata budaya Iban. Tampilannya berwarna merah karat kain pua kumbu, dengan kain tenun bertulis aksara Iban yang berayun mengikuti tetikus.">')
potong("@font-face{font-family:'Aksara Jawa';src:url('fonts/NotoSansJavanese-Regular.woff2')", "U+A980-A9DF}\n@font-face{font-family:'Aksara Jawa';src:url('fonts/NotoSansJavanese-Bold.woff2') format('woff2');font-weight:551 700;font-display:swap;unicode-range:U+20,U+A0,U+200C,U+200D,U+25CC,U+A980-A9DF}",
       "@font-face{font-family:'Aksara Iban';src:url('fonts/BatangAi-Regular.woff2') format('woff2');font-weight:400 700;font-display:swap;size-adjust:125%;unicode-range:U+E1C0-E1FA}")
s = s.replace("'Aksara Jawa','Noto Sans Javanese'", "'Aksara Iban'")
s = s.replace('"Aksara Jawa"', '"Aksara Iban"')

# Palet: merah karat dan krem kain pua kumbu, hitam tinta tenun, cokelat kayu rumah panjai
potong(' --hero:light-dark(#efe5d6,#1e1712);', ' --aks:light-dark(#3a2717,#f5ede3);',
       ' --hero:light-dark(#f0e4da,#1a100c);--g1:light-dark(#d4a48f,#5c3226);--g2:light-dark(#e0bba9,#4b2a20);--g3:light-dark(#ead0c2,#3b2119);--g4:light-dark(#f2e0d6,#2c1912);\n'
       f' --aksen:light-dark({AKSEN},{AKSEN_GELAP});\n'
       ' --lempeng-garis:light-dark(#2a1712,#7a5a4e);--lempeng-isi:light-dark(#8a2a1c,#6e2116);--kilau:light-dark(#ffffff,#fff3ea);--bulan:light-dark(#faf3ec,#2a1812);--aksen-ink:light-dark(#ffffff,#2a0d07);\n'
       ' --kayu:light-dark(#5a3a24,#7a5238);--kain-tinta:#f4e6cf;\n'
       ' --bg:light-dark(#faf6f2,#120c0a);--card:light-dark(#ffffff,#1c1310);--ink:light-dark(#22140f,#f1e7e1);\n'
       ' --soft:light-dark(#6e5a51,#bba59b);--line:light-dark(#ecdfd7,#3a2a24);--hover:light-dark(#f7ece6,#2a1c17);\n'
       ' --aks:light-dark(#22140f,#f6ede8);')
for a, b in [('#3a2717', '#22140f'), ('%233a2717', '%2322140f'), ('#8b5a2b', AKSEN), ('#e0b787', AKSEN_GELAP),
             ('#6e4520', '#2a1712'), ('#f8f1e6', '#fbf5f0')]:
    s = s.replace(a, b)
rep("soga: ['#ecd7b8', '#cfa676']", "krem: ['#f2e3c9', '#d6bb8e']")
rep("sogan: ['#5a3518', '#26140a']", "karat: ['#8a2a1c', '#3a0f08']")
s = s.replace(f"['{AKSEN}', 'soga']", f"['{AKSEN}', 'merah pua kumbu']").replace("['#22140f', 'cokelat sogan']", "['#22140f', 'hitam tenun']")

# ---------------- Hero: kain pua kumbu bertulis aksara Iban ----------------
BILAH = re.search(r'<path id="bilah" d="([^"]+)"', s).group(1)
s = s.replace('.keris-svg', '.lempeng-svg').replace('--keris-garis', '--lempeng-garis').replace('--keris-isi', '--lempeng-isi')
rep('#keris{pointer-events:auto;cursor:pointer;transform-box:view-box;transform-origin:262px 570px}',
    '#lempeng{pointer-events:auto;cursor:pointer;transform-box:view-box;transform-origin:262px 96px}\n'
    '.lempeng-svg text{font-family:\'Aksara Iban\',sans-serif;fill:var(--kain-tinta)}')
rep('.lempeng-svg{right:max(4vw,8px);top:clamp(90px,10vw,120px);height:calc(100% - clamp(210px,20vw,240px));width:auto;max-width:48vw}',
    '.lempeng-svg{right:max(3vw,8px);top:clamp(90px,10vw,120px);height:calc(100% - clamp(210px,20vw,240px));width:auto;max-width:50vw}')
rep('  .lempeng-svg{display:block;opacity:1;top:54px;right:-4px;height:196px;width:auto;max-width:none}',
    '  .lempeng-svg{display:block;opacity:1;top:52px;right:-22px;height:200px;width:auto;max-width:none}')

# Pua kumbu: kain tenun ikat Iban, merah karat dengan motif krem berupa ketupat berkait (motif buah/rangka),
# digantung pada sebatang kayu. Di tengahnya dua baris aksara Iban: URUP / IBAN.
X0, X1, Y0, Y1 = 150, 374, 104, 680
KREM, HITAM, EMAS = '#f4e6cf', '#2a1712', '#d9a441'
baris = af('Urup', 'Iban')
tulisan = ''.join(f'<text x="262" y="{y}" text-anchor="middle" font-size="58">{h}</text>' for h, y in zip(baris, (372, 446)))
def ketupat_kait(cx, cy, r):
    """Ketupat dengan kait di keempat sudut, motif dasar pua kumbu."""
    d = f'M{cx},{cy - r} L{cx + r},{cy} L{cx},{cy + r} L{cx - r},{cy} Z'
    kait = ''.join(f'M{cx + dx * r},{cy + dy * r} l{dx * r * .35:.1f},{dy * r * .35:.1f} l{-dy * r * .22:.1f},{dx * r * .22:.1f}'
                   for dx, dy in ((0, -1), (1, 0), (0, 1), (-1, 0)))
    return (f'<path d="{d}" fill="none" stroke="{KREM}" stroke-width="3"/>'
            f'<path d="{kait}" fill="none" stroke="{KREM}" stroke-width="2.4" stroke-linecap="round"/>'
            f'<path d="M{cx},{cy - r * .4} L{cx + r * .4},{cy} L{cx},{cy + r * .4} L{cx - r * .4},{cy} Z" fill="{HITAM}" stroke="{KREM}" stroke-width="1.6"/>')
motif_atas = ''.join(ketupat_kait(cx, cy, 30) for cy in (160, 236) for cx in (194, 262, 330))
motif_bawah = ''.join(ketupat_kait(cx, cy, 30) for cy in (548, 624) for cx in (194, 262, 330))
pinggir = ''.join(f'<path d="M{x},{Y0 + 8} V{Y1 - 8}" stroke="{KREM}" stroke-width="2.4" stroke-dasharray="10 7"/>' for x in (X0 + 12, X1 - 12))
pita = ''.join(f'<rect x="{X0 + 18}" y="{y}" width="{X1 - X0 - 36}" height="4" fill="{KREM}"/>' for y in (292, 296 + 6, 492, 486))
rumbai = ''.join(f'<path d="M{x},{Y1} q{(-1) ** i * 3},14 0,30" stroke="{KREM if i % 2 else EMAS}" stroke-width="3" fill="none" stroke-linecap="round"/>'
                 for i, x in enumerate(range(X0 + 8, X1 - 4, 12)))
TEPI = f'M{X0},{Y0} H{X1} V{Y1} H{X0} Z'
PUSTAKA = f'''  <svg class="lempeng-svg" viewBox="0 0 520 780" aria-hidden="true">
    <defs>
      <linearGradient id="kilau" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="140" y2="70" gradientTransform="translate(230 80)">
        <stop offset="0" style="stop-color:var(--kilau)" stop-opacity="0"/>
        <stop offset=".42" style="stop-color:var(--kilau)" stop-opacity="0"/>
        <stop offset=".5" style="stop-color:var(--kilau)" stop-opacity=".3"/>
        <stop offset=".58" style="stop-color:var(--kilau)" stop-opacity="0"/>
        <stop offset="1" style="stop-color:var(--kilau)" stop-opacity="0"/>
      </linearGradient>
      <clipPath id="atap-klip"><path d="{TEPI}"/></clipPath>
      <!-- Bilah keris, dipakai pola "Keris" di editor gambar -->
      <path id="bilah" d="{BILAH}"/>
    </defs>
    <g class="lapis" data-d=".25"><circle cx="262" cy="390" r="236" fill="var(--bulan)"/></g>
    <g class="lapis" data-d=".6" fill="none" stroke="var(--g1)" stroke-width="1.5" stroke-linecap="round" opacity=".8">
      <!-- Riak Batang Ai -->
      <path d="M-40,736 C40,722 90,746 160,734 S280,720 340,734 S460,746 560,734"/>
      <path d="M20,762 C90,752 140,770 210,760 S330,748 400,760 S500,770 580,760"/>
      <path d="M-40,200 C40,186 90,212 160,200 S280,186 340,200"/>
    </g>
    <g class="lapis" data-d="1">
      <!-- Pua kumbu, kain tenun ikat Iban, tergantung pada sebatang kayu.
           Tulisannya dalam aksara Iban: URUP IBAN. -->
      <g id="lempeng" role="presentation">
        <rect x="{X0 - 34}" y="{Y0 - 14}" width="{X1 - X0 + 68}" height="14" rx="7" fill="var(--kayu)"/>
        <path d="M{X0 + 30},{Y0 - 14} L262,48 L{X1 - 30},{Y0 - 14}" fill="none" stroke="var(--kayu)" stroke-width="3"/>
        <path d="{TEPI}" fill="var(--lempeng-isi)" stroke="var(--lempeng-garis)" stroke-width="3"/>
        {rumbai}
        <g clip-path="url(#atap-klip)">{pinggir}{motif_atas}{motif_bawah}{pita}
          <rect x="{X0 + 24}" y="318" width="{X1 - X0 - 48}" height="150" rx="6" fill="{HITAM}" opacity=".55"/>
          {tulisan}
          <rect x="140" y="60" width="244" height="690" fill="url(#kilau)" opacity=".9"/>
        </g>
      </g>
    </g>
  </svg>
'''
potong('  <svg class="keris-svg" viewBox="0 0 520 820" aria-hidden="true">', '  <svg class="gunung"', PUSTAKA + '  <svg class="gunung"')

# Interaksi hero
rep("  // Hero: keris memiring dan berkilau mengikuti tetikus, kabut dan bulan bergeser (paralaks)",
    "  // Hero: pua kumbu berayun dan berkilau mengikuti tetikus, kabut dan bulan bergeser (paralaks)")
rep("  const keris = document.getElementById('keris');", "  const keris = document.getElementById('lempeng');")
rep("  // Klik keris: kilau menyapu bilah dari pangkal ke ujung", "  // Klik pua kumbu: kilau menyapu dari atas ke bawah")
rep("keris.style.transform = `rotate(${(cx * 6).toFixed(2)}deg)`;", "keris.style.transform = `rotate(${(cx * -3).toFixed(2)}deg)`;")
rep("sapu = (1 - (1 - p) ** 3) * 460;", "sapu = -60 + (1 - (1 - p) ** 3) * 720;")
rep("    l.value = 'Aksara Jawa';", "    l.value = 'Urup Iban';")

# Nav dan judul
rep('<li class="basa"><a href="../sunda/" title="Alih aksara Sunda">Aksara Sunda</a></li>',
    '<li class="basa"><a href="../kanayatn/" title="Alih aksara Kanayatn">Aksara Kanayatn</a></li>')
rep('<a class="merek" href="#alat"><span class="aks" aria-hidden="true">ꦗ</span>Alih aksara Jawa</a>',
    f'<a class="merek" href="#alat"><span class="aks" aria-hidden="true">{KA}</span>Alih aksara Iban</a>')
rep('<li class="teks"><a href="#paribasan">Paribasan</a></li>', '<li class="teks"><a href="#kata-iban">Kata Iban</a></li>')
rep('<p class="salam"><span class="aks" lang="jv-Java">ꦱꦸꦒꦼꦁ ꦫꦮꦸꦃ</span> Sugeng rawuh</p>',
    f'<p class="salam"><span class="aks" lang="{LANG}">{SALAM}</span> Selamat datai</p>')
rep('<h1>Alih aksara <i>Jawa</i></h1>', '<h1>Alih aksara <i>Iban</i></h1>')
rep('<a href="#paribasan">Paribasan</a><a href="#huruf">Huruf</a><a href="#tanya">Tanya jawab</a><a class="ganti-basa" href="../sunda/">Aksara Sunda</a>',
    '<a href="#kata-iban">Kata Iban</a><a href="#huruf">Huruf</a><a href="#tanya">Tanya jawab</a><a class="ganti-basa" href="../kanayatn/">Aksara Kanayatn</a>')
rep('<p class="lead">Ketik dalam huruf Latin, aksara Jawa langsung muncul, lengkap dengan pasangan dan sandhangan. Bisa juga sebaliknya, dari aksara ke Latin.</p>',
    '<p class="lead">Aksara Iban dari Sarawak, diciptakan Dunging anak Gunggu: 16 simbol konsonan serta simbol vokal dan rima. Ketik dalam huruf Latin, aksaranya langsung muncul. <a href="#belum-unicode">Belum ada di Unicode</a>, jadi tulisannya hanya tampil dengan font Batang Ai buatan situs ini.</p>')
seg = json.loads(subprocess.check_output(['node', '-e', 'const K=require(%s);console.log(JSON.stringify(K.analisis("Urup Iban").map(s=>[s.a,s.l])))' % json.dumps(MESIN)]))
spans = ''.join(f'<span data-l="{l}">{a}</span>' if l.strip() else ' ' for a, l in seg)
potong('<button type="button" class="hero-aks aks" id="hero-aks" aria-label="Tulis Aksara Jawa di kotak Latin">', '</button>',
       f'<button type="button" class="hero-aks aks" id="hero-aks" aria-label="Tulis Urup Iban di kotak Latin">{spans}</button>')

# ---------------- Alat ----------------
potong('<button type="button" id="tik-swara-hp"', '</button>', '')
potong('        <button type="button" id="tik-swara"', '</button>\n', '')
rep('''<textarea id="latin" spellcheck="false" autocomplete="off">Sugeng rawuh ing tanah Jawa.
Alon-alon waton kelakon.</textarea>''',
    '''<textarea id="latin" spellcheck="false" autocomplete="off">Selamat datai.
Agi idup agi ngelaban.</textarea>''')
rep('<button type="button" id="pb-acak" class="hanya-maju">Paribasan acak</button>', '<button type="button" id="pb-acak" class="hanya-maju">Kata acak</button>')
potong('      <p class="cat hanya-balik">Tempel tulisan aksara Jawa di sini.', '</p>\n      <p class="cat hanya-maju">',
       '      <p class="cat hanya-balik">Tempel tulisan aksara Iban yang disalin dari situs ini. Awal kalimat otomatis diberi huruf kapital.</p>\n      <p class="cat hanya-maju">')
potong('<p class="cat hanya-maju">e = pepet', '</p>',
       f'<p class="cat hanya-maju">Simbol konsonan dibaca mati; vokal ditulis tersendiri: <b>a</b>, <b>i</b> dengan simbol e, <b>u</b> dengan simbol uw, <b>o</b>. '
       f'Vokal yang ditutup konsonan ditulis dengan satu simbol rima, dan pepet (e) tidak ditulis: <b>pantun</b> → <span class="aks">{C_PANTUN}</span> (pa·an·ta·un), '
       f'<b>selamat</b> → <span class="aks">{C_SELAMAT.split(" ")[0]}</span> (sa·la·a·ma·at). Angka dan tanda baca tetap Latin.</p>')
rep('<span id="lbl-kanan">Aksara Jawa</span> <span class="aks hanya-maju" aria-hidden="true">ꦲꦏ꧀ꦱꦫ ꦗꦮ</span>',
    f'<span id="lbl-kanan">Aksara Iban</span> <span class="aks hanya-maju" aria-hidden="true">{JUDUL}</span>')
rep('<div class="seg hanya-maju" role="group" aria-label="Spasi antarkata">', '<div class="seg hanya-maju" role="group" aria-label="Spasi antarkata" style="display:none">')
rep('<div class="seg" role="group" aria-label="Spasi antarkata" id="g-spasi-baris">', '<div class="seg" role="group" aria-label="Spasi antarkata" id="g-spasi-baris" style="display:none">')
rep('<div id="hasil" class="aks" lang="jv-Java" aria-live="polite"></div>', f'<div id="hasil" class="aks" lang="{LANG}" aria-live="polite"></div>')
rep('<p><b>Mau menulis aksara Jawa di aplikasi lain?</b> Pasang font aksara Jawa, misalnya Noto Sans Javanese, agar pasangannya tampil seperti di sini. Untuk WhatsApp atau Instagram, jadikan gambar saja.</p>\n        <a class="sekunder" href="https://fonts.google.com/noto/specimen/Noto+Sans+Javanese">Font Noto</a>',
    '<p><b>Mau menulis aksara Iban di aplikasi lain?</b> Aksara ini belum ada di Unicode, jadi teks yang disalin hanya tampil bila font Batang Ai terpasang; tanpa font itu tampil kotak-kotak. Untuk WhatsApp atau Instagram, jadikan gambar saja.</p>\n        <a class="sekunder" href="fonts/BatangAi-Regular.ttf" download>Unduh font Batang Ai</a>')
rep("#tik-swara .aks{font-size:18px;line-height:1;margin-left:2px;color:var(--aksen)}\n", '')
rep(".swara-cepat{font-family:'Aksara Iban',sans-serif!important}\n", '')
rep('  #tik-e,#tik-swara,#hapus{display:none}\n  .swara-cepat{min-width:44px;padding:0 8px;font-size:18px}\n', '  #hapus{display:none}\n')
s = s.replace('Sorot atau sentuh suku kata untuk melihat cara membacanya.', 'Sorot atau sentuh huruf untuk melihat cara membacanya.')

# Skrip alat
rep("  const { alihAksara, analisis, balik, NGLEGENA } = window.AksaraJawa;",
    "  const { alihAksara, analisis, balik, SIMBOL, KONSONAN, VOKAL_RIMA } = window.AksaraIban;")
s = s.replace("'aksj-'", "'aksib-'")
rep("encodeURIComponent('Alih aksara Jawa')", "encodeURIComponent('Alih aksara Iban')")
rep("$('lbl-kiri').textContent = a === 'maju' ? 'Tulisan Latin' : 'Aksara Jawa';", "$('lbl-kiri').textContent = a === 'maju' ? 'Tulisan Latin' : 'Aksara Iban';")
rep("$('lbl-kanan').textContent = a === 'maju' ? 'Aksara Jawa' : 'Tulisan Latin';", "$('lbl-kanan').textContent = a === 'maju' ? 'Aksara Iban' : 'Tulisan Latin';")
rep("    hasil.lang = a === 'maju' ? 'jv-Java' : 'jv';\n    latin.lang = a === 'maju' ? 'jv' : 'jv-Java';",
    f"    hasil.lang = a === 'maju' ? '{LANG}' : '{LANG_LATN}';\n    latin.lang = a === 'maju' ? '{LANG_LATN}' : '{LANG}';")
rep("  const CONTOH = ['Sugeng énjing', 'Yogyakarta', 'Surakarta', 'Semarang', 'sastra', 'kraton', 'Indonésia', 'Ajining dhiri dumunung ana ing lathi'];",
    "  const CONTOH = ['Sarawak', 'Kuching', 'Sri Aman', 'Lubok Antu', 'Batang Ai', 'Gawai', 'Kenyalang', 'Ngajat', 'Rumah panjai', 'Pantun Iban'];")
rep("  setSpasi(ambil('spasi') === 'ya');", "  setSpasi(true);")

HURUF_JS = r'''  const tile = (aks, lat, nama, sisipan = lat) =>
    `<button type="button" class="tile" data-s="${sisipan}"><span class="aks">${aks}</span><b>${lat}</b>${nama ? `<small>${nama}</small>` : ''}</button>`;
  // Konsonan dibaca mati; nama di bagan memakai vokal a (ba, cha, da, ...)
  $('g-wyanjana').innerHTML = KONSONAN.map(n => tile(SIMBOL[n], n, '', n === 'cha' ? 'ch' : n.slice(0, -1))).join('');
  const VOKAL = [['a', 'a', ''], ['e', 'i', 'simbol e'], ['uw', 'u', 'simbol uw'], ['o', 'o', '']];
  $('g-ngimbang').innerHTML = VOKAL.map(([n, l, k]) => tile(SIMBOL[n], l, k)).join('');
  // Rima: vokal + penutup. Lima simbol belum jelas bunyinya dan tidak dipakai otomatis.
  const BELUM = ['ei', 'eig', 'ein', 'eix', 'oug'];
  const BACA = { ieh: 'ih', iem: 'im', ieng: 'ing' };
  $('g-sandhangan').innerHTML = VOKAL_RIMA.filter(n => !VOKAL.some(v => v[0] === n)).map(n =>
    BELUM.includes(n) ? tile(SIMBOL[n], n, 'bunyi belum pasti', '') : tile(SIMBOL[n], n, BACA[n] ? `juga ${BACA[n]}` : '', BACA[n] || n)).join('');
  document.querySelector('.ref').addEventListener('click', e => {
    const b = e.target.closest('.tile'); if (!b || !b.dataset.s) return;
    sisip(b.dataset.s);
  });
'''
potong("  const SANDHANGAN = [['ꦏꦶ', 'ki', 'wulu']", "    sisip((b.closest('#g-swara, #g-murda') ? '^' : '') + b.dataset.s);\n  });\n", HURUF_JS)
rep("$('status').textContent = arah === 'maju' ? 'Tersalin. Pasang font aksara Jawa agar pasangan tampil, atau pakai Buat gambar.' : 'Tersalin';",
    "$('status').textContent = arah === 'maju' ? 'Tersalin. Teks tampil sebagai aksara Iban hanya bila font Batang Ai terpasang, atau pakai Buat gambar.' : 'Tersalin';")
potong("  // Aksara gedhé:", "  // Tombol é di atas kotak", "  // Tombol é di atas kotak")

# ---------------- Kata-kata Iban (pengganti paribasan) ----------------
KATA_DATA = [
    {'l': 'Selamat datai', 'a': 'Ucapan selamat datang dalam bahasa Iban. Kalimat "selamat datai bala pemacha" (selamat datang, para pembaca) dipakai sebagai contoh tulisan dalam font LaserIban.',
     's': 'Ucapan'},
    {'l': 'Gawai Dayak', 'a': 'Pesta syukur panen padi orang Dayak di Sarawak, dirayakan setiap 1 Juni sejak 1965. Rumah panjai ramai dengan tarian ngajat, tuak, dan kunjungan keluarga.',
     's': 'Pesta'},
    {'l': 'Pua kumbu', 'a': 'Kain tenun ikat Iban, biasanya merah karat dan krem. Motifnya ditenun perempuan Iban, sebagian konon diterima lewat mimpi, dan kain ini dipakai dalam upacara adat.',
     's': 'Kain'},
    {'l': 'Rumah panjai', 'a': 'Rumah panjang Iban yang berdiri di atas tiang di tepi sungai. Setiap keluarga punya bilik sendiri, dan semua berbagi ruai, serambi panjang tempat berkumpul.',
     's': 'Rumah'},
    {'l': 'Kenyalang', 'a': 'Burung enggang badak, burung yang dimuliakan orang Iban dan menjadi lambang Sarawak, yang dijuluki Bumi Kenyalang. Patung kenyalang diarak dalam pesta Gawai Kenyalang.',
     's': 'Burung'},
    {'l': 'Agi idup agi ngelaban', 'a': 'Ungkapan Iban yang terkenal: "selagi hidup, terus melawan". Semangat untuk tidak menyerah selama hayat masih dikandung badan.',
     's': 'Ungkapan'},
]
for k in KATA_DATA:
    k['x'] = af(k['l'])[0]
kartu = '\n'.join(
    f'''    <figure class="kutip" data-i="{i}">
      <blockquote><p class="aks" lang="{LANG}">{html.escape(k['x'])}</p><p class="l" lang="{LANG_LATN}">{html.escape(k['l'])}</p></blockquote>
      <p class="arti">{html.escape(k['a'])}</p>
      <figcaption>{html.escape(k['s'])}</figcaption>
      <div class="row"><button type="button" data-aksi="tulis">Tulis di alat</button><button type="button" data-aksi="gambar">Jadikan gambar</button></div>
    </figure>''' for i, k in enumerate(KATA_DATA))
KATA_HTML = f'''<section class="kt" id="kata-iban"><div class="wrap">
  <div class="pb-kepala">
    <p class="kicker"><span class="aks" aria-hidden="true">{KATA_A}</span> Bumi Kenyalang</p>
    <h2>Kata-kata Iban</h2>
    <p class="isi">Ucapan, pesta, kain, rumah, burung, dan ungkapan dari orang Iban di Sarawak, ditulis dalam aksara Iban. Klik <b>Tulis di alat</b> untuk melihat uraian tiap simbolnya.</p>
  </div>
  <div class="kutip-daftar">
{kartu}
  </div>
</div></section>'''
potong('<section class="pb" id="paribasan"><div class="wrap">', '</div></section>', KATA_HTML)

KATA_CSS = '''
/* Kata-kata Iban */
.kt{padding:clamp(56px,8vw,96px) 0 clamp(24px,4vw,40px)}
.kutip-daftar{columns:3 300px;column-gap:16px;margin-top:28px}
.kutip{margin:0 0 16px;break-inside:avoid;background:var(--card);border:1px solid var(--line);border-radius:18px;padding:22px 22px 18px;display:flex;flex-direction:column;gap:10px}
.kutip blockquote{margin:0}
.kutip .aks{font-size:30px;line-height:1.6;color:var(--aks);margin:0;overflow-wrap:anywhere}
.kutip .l{font:italic 400 19px/1.45 var(--serif);color:var(--ink);margin:6px 0 0}
.kutip .arti{margin:0;color:var(--soft);font-size:15px}
.kutip figcaption{font-size:13px;color:var(--aksen);font-weight:600}
.kutip .row{margin-top:auto;padding-top:6px}
'''
rep('/* Arah & uraian */', KATA_CSS + '\n/* Arah & uraian */')

KATA_JS = '''<script>
{
  // Kata-kata Iban: tulis ke alat atau jadikan gambar
  const $ = id => document.getElementById(id);
  const DATA = %s;
  const isi = t => { const l = $('latin'); if ($('arah-balik').getAttribute('aria-pressed') === 'true') $('arah-maju').click(); l.value = t; l.dispatchEvent(new Event('input', { bubbles: true })); };
  document.querySelector('.kutip-daftar').addEventListener('click', e => {
    const b = e.target.closest('button[data-aksi]'); if (!b) return;
    const t = DATA[b.closest('.kutip').dataset.i];
    if (b.dataset.aksi === 'tulis') { isi(t); $('alat').scrollIntoView({ behavior: 'smooth', block: 'start' }); }
    else { window.editorAksara?.muat(t, { pasangan: true, spasi: true }); $('gambar').scrollIntoView({ behavior: 'smooth', block: 'start' }); }
  });
  // Tombol "Kata acak" di alat alih aksara
  $('pb-acak').addEventListener('click', () => isi(DATA[Math.floor(Math.random() * DATA.length)]));
}
</script>''' % json.dumps([k['l'] for k in KATA_DATA], ensure_ascii=False)
potong('<script>\n{\n  // Lorem ipsum paribasan Jawa', '</script>', KATA_JS)

# ---------------- Huruf ----------------
HURUF_HTML = f'''<section class="ref" id="huruf"><div class="wrap">
  <div class="judul">
    <h2>Simbol aksara Iban</h2>
    <span class="aks" aria-hidden="true">{JUDUL}</span>
    <p class="cat">Klik simbol untuk menambahkannya ke kotak Latin.</p>
    <p class="cat">Bentuk simbol mengikuti bagan resmi Urup Iban (59 simbol), digambar ulang dengan goresan bulat. Kodenya di Area Penggunaan Pribadi Unicode, karena aksara Iban belum ada di Unicode.</p>
  </div>
  <h3>Konsonan <span class="aks" aria-hidden="true">{HURUF_A}</span><small>16 simbol, dibaca mati: ba = b</small></h3>
  <div class="grid" id="g-wyanjana"></div>
  <h3>Vokal <span class="aks" aria-hidden="true">{VOKAL_A}</span><small>i ditulis dengan simbol e, u dengan simbol uw; pepet tidak ditulis</small></h3>
  <div class="grid" id="g-ngimbang"></div>
  <h3>Rima <span class="aks" aria-hidden="true">{RIMA_A}</span><small>vokal + konsonan penutup dalam satu simbol</small></h3>
  <div class="grid" id="g-sandhangan"></div>
</div></section>'''
potong('<section class="ref" id="huruf"><div class="wrap">', '</div></section>', HURUF_HTML)

# ---------------- Tanya jawab ----------------
A_ = lambda t: f'<span class="aks" lang="{LANG}">{t}</span>'
SUMBER_HTML = ('Sumber: bagan resmi "URUP IBAN" (Dunging ak Gunggu; Assoc. Prof. Dr. Bromeley Philip, UiTM Sarawak); '
               '<a href="https://en.wikipedia.org/wiki/Dunging_script">Wikipedia: Dunging script</a>; '
               '<a href="https://www.omniglot.com/writing/dunging.htm">Omniglot: Dunging script</a>; '
               '<a href="https://www.endangeredalphabets.net/alphabets/iban-dunging/">Endangered Alphabets: Iban (Dunging)</a>; '
               '<a href="https://www.theborneopost.com/2021/07/11/dunging-script-into-the-millennium/">The Borneo Post (2021)</a>; '
               'naskah contoh "Pantun Iban Lenyau Surat" di <a href="http://ibanalphabet.blogspot.com/2010/">ibanalphabet.blogspot.com</a>.')
FAQ = [
    ('Apa itu aksara Iban?',
     'Aksara Iban, disebut juga aksara Dunging atau Urup Iban, adalah aksara untuk bahasa Iban di Sarawak, Malaysia. Aksara ini diciptakan Dunging anak Gunggu (1904–1985) pada 1947. Awalnya ada 77 simbol, lalu pada 1962 ia menyederhanakannya menjadi 59 simbol: 16 konsonan serta simbol vokal dan rima. Aksara ini jarang dipakai. Sejak 2010 Bromeley Philip dari UiTM Sarawak membuat font LaserIban dan mempromosikannya kembali.',
     'Aksara Iban, disebut juga <b>aksara Dunging</b> atau <i>Urup Iban</i>, adalah aksara untuk bahasa Iban di Sarawak, Malaysia. Aksara ini diciptakan <b>Dunging anak Gunggu</b> (1904–1985) pada 1947. Awalnya ada 77 simbol, lalu pada 1962 ia menyederhanakannya menjadi <b>59 simbol</b>: 16 konsonan serta simbol vokal dan rima. Aksara ini jarang dipakai. Sejak 2010 Bromeley Philip dari UiTM Sarawak membuat font LaserIban dan mempromosikannya kembali.'),
    ('Kenapa teks yang disalin tampil kotak-kotak?',
     'Aksara Iban belum ada di Unicode, standar huruf komputer. Simbolnya ditaruh di Area Penggunaan Pribadi (Private Use Area) U+E1C0–U+E1FA dan hanya tampil dengan font Batang Ai buatan situs ini. Di perangkat lain teksnya tampil sebagai kotak. Untuk dibagikan ke WhatsApp atau Instagram, jadikan gambar dengan editor gambar. Fontnya bisa diunduh gratis dengan lisensi SIL Open Font License 1.1.',
     'Aksara Iban belum ada di <b>Unicode</b>, standar huruf komputer. Simbolnya ditaruh di Area Penggunaan Pribadi (<i>Private Use Area</i>) U+E1C0–U+E1FA dan hanya tampil dengan font <b>Batang Ai</b> buatan situs ini. Di perangkat lain teksnya tampil sebagai kotak. Untuk dibagikan ke WhatsApp atau Instagram, jadikan gambar dengan <a href="#gambar">editor gambar</a>. Fontnya bisa <a href="fonts/BatangAi-Regular.ttf" download>diunduh gratis</a> dengan lisensi SIL Open Font License 1.1.'),
    ('Bagaimana cara aksara Iban menulis kata?',
     'Simbol konsonan dibaca mati, jadi simbol ba dibaca b. Vokal ditulis dengan simbolnya sendiri: a, e untuk bunyi i, uw untuk bunyi u, dan o. Vokal yang ditutup konsonan ditulis dengan satu simbol rima, misalnya an, at, ai, au. Pepet (e) tidak ditulis. Contohnya dari naskah Pantun Iban Lenyau Surat: Pantun ditulis pa·an·ta·un, Iban ditulis e·ba·an, lenyau ditulis la·nya·au, dan surat ditulis sa·uw·ra·at.',
     'Simbol konsonan dibaca mati, jadi simbol <i>ba</i> dibaca b. Vokal ditulis dengan simbolnya sendiri: <b>a</b>, <b>e</b> untuk bunyi i, <b>uw</b> untuk bunyi u, dan <b>o</b>. Vokal yang ditutup konsonan ditulis dengan satu <b>simbol rima</b>, misalnya an, at, ai, au. Pepet (e) tidak ditulis. Contohnya dari naskah <i>Pantun Iban Lenyau Surat</i>: <i>Pantun</i> ' + A_(C_PANTUN) + ' pa·an·ta·un, <i>Iban</i> ' + A_(C_IBAN) + ' e·ba·an, <i>lenyau</i> ' + A_(C_LENYAU) + ' la·nya·au, dan <i>surat</i> ' + A_(C_SURAT) + ' sa·uw·ra·at.'),
    ('Apakah semua aturan di situs ini pasti benar?',
     'Belum semuanya. Aturan dasarnya diambil dari naskah contoh dan font LaserIban, tetapi tidak ada tata tulis lengkap yang bisa dirujuk. Ada empat aturan buatan situs ini. Pertama, vokal + konsonan yang tidak punya simbol rima ditulis vokal lalu konsonan, misalnya bilik ditulis ba·e·la·e·ka. Kedua, pepet di awal kata ditulis dengan simbol e. Ketiga, w ditulis dengan simbol uw dan h di depan vokal tidak ditulis. Keempat, f, v, z, q, x ditulis p, b, j, k, ks. Lima simbol rima (ei, eig, ein, eix, oug) belum jelas bunyinya, jadi ditampilkan di tabel tetapi tidak dipakai otomatis. Bila tahu aturan yang benar, kirim masukan lewat tombol Saran.',
     'Belum semuanya. Aturan dasarnya diambil dari naskah contoh dan font LaserIban, tetapi tidak ada tata tulis lengkap yang bisa dirujuk. Ada empat aturan buatan situs ini:<br>1. Vokal + konsonan yang tidak punya simbol rima ditulis vokal lalu konsonan: <i>bilik</i> ba·e·la·e·ka.<br>2. Pepet di awal kata ditulis dengan simbol e: <i>enda</i> ' + A_(C_ENDA) + '.<br>3. <b>w</b> ditulis dengan simbol uw (<i>Sarawak</i> ' + A_(C_SARAWAK) + '), dan <b>h</b> di depan vokal tidak ditulis.<br>4. <b>f, v, z, q, x</b> ditulis p, b, j, k, ks.<br>Lima simbol rima (ei, eig, ein, eix, oug) belum jelas bunyinya, jadi ditampilkan di tabel tetapi tidak dipakai otomatis. Bila tahu aturan yang benar, kirim masukan lewat tombol <b>Saran</b>.'),
    ('Apakah aksara Iban aksara kuno?',
     'Tidak. Aksara Iban adalah ciptaan abad ke-20 oleh seorang Iban, Dunging anak Gunggu, yang tidak pernah bersekolah. Sebelumnya orang Iban mengandalkan tradisi lisan; para lemambang (penyair ritual) memakai papan turai, papan berukir sebagai alat bantu mengingat syair, tetapi itu bukan tulisan untuk bahasa sehari-hari.',
     'Tidak. Aksara Iban adalah ciptaan abad ke-20 oleh seorang Iban, Dunging anak Gunggu, yang tidak pernah bersekolah. Sebelumnya orang Iban mengandalkan tradisi lisan; para <i>lemambang</i> (penyair ritual) memakai <i>papan turai</i>, papan berukir sebagai alat bantu mengingat syair, tetapi itu bukan tulisan untuk bahasa sehari-hari.'),
    ('Bagaimana cara mengubah tulisan Latin ke aksara Iban?',
     'Ketik atau tempel tulisan Latin dalam ejaan bahasa Iban di kotak alih aksara. Aksara Iban langsung muncul di sebelahnya. Sorot atau sentuh simbol untuk melihat bacaannya. Untuk arah sebaliknya, pilih Aksara → Latin; pepet yang tidak ditulis tidak bisa dikembalikan.',
     'Ketik atau tempel tulisan Latin dalam ejaan bahasa Iban di <a href="#alat">kotak alih aksara</a>. Aksara Iban langsung muncul di sebelahnya: <i>Selamat datai</i> ' + A_(C_SELAMAT) + '. Sorot atau sentuh simbol untuk melihat bacaannya. Untuk arah sebaliknya, pilih <b>Aksara → Latin</b>; pepet yang tidak ditulis tidak bisa dikembalikan.'),
    ('Apakah aksara Iban punya angka?',
     'Bagan Urup Iban tidak memuat angka. Di situs ini angka dan tanda baca dibiarkan seperti huruf Latin.',
     'Bagan Urup Iban tidak memuat angka. Di situs ini angka dan tanda baca dibiarkan seperti huruf Latin.'),
    ('Dari mana bentuk simbol di situs ini?',
     'Font Batang Ai digambar oleh Mahesa Muhammad Elba dengan goresan bulat, mengikuti bagan resmi Urup Iban dari Dunging anak Gunggu dan Bromeley Philip (UiTM Sarawak). Nama font diambil dari Batang Ai, sungai di kawasan Lubok Antu, Sarawak. Font ini berlisensi SIL Open Font License 1.1.',
     'Font <b>Batang Ai</b> digambar oleh Mahesa Muhammad Elba dengan goresan bulat, mengikuti bagan resmi Urup Iban dari Dunging anak Gunggu dan Bromeley Philip (UiTM Sarawak). Nama font diambil dari Batang Ai, sungai di kawasan Lubok Antu, Sarawak. Font ini berlisensi SIL Open Font License 1.1.<br><small>' + SUMBER_HTML + '</small>'),
    ('Apakah alih aksara Iban ini gratis dan aman?',
     'Ya, gratis. Semua proses berjalan di browser, jadi teks yang diketik dan foto yang diunggah tidak dikirim ke server.',
     'Ya, gratis. Semua proses berjalan di browser, jadi teks yang diketik dan foto yang diunggah tidak dikirim ke server.'),
]
PEMBUAT_TANYA = 'Siapa yang membuat alih aksara Iban ini?'
PEMBUAT_TEKS = ('Situs ini dibuat oleh Mahesa Muhammad Elba, yang juga membuat alih aksara Sunda, Jawa, Kawi, Bali, Batak, Rejang, Lontara, Burung, Jawi, Minangkabau, Pallawa, Incung, Bima, Kanayatn, Bilang-bilang, Sumbawa, Sunda Kuno, Lota, Gayo, dan Alifuru, '
                'serta font Sunda Pasangan, Tambo Alam, Yupa, Tanjung Tanah, Sangaji Kai, Adil Talino, Elong Maliung, Lawas, Pakuan, Kelimutu, Lut Tawar, Nunusaku, dan Batang Ai.')

daftar = []
for i, (q, _, h) in enumerate(FAQ):
    idnya = ' id="belum-unicode"' if i == 1 else ''
    daftar.append(f'''    <details{idnya}{' open' if i in (0, 1, 2) else ''}>
      <summary><h3>{q}</h3></summary>
      <p>{h}</p>
    </details>''')
lama_pembuat = re.search(r'    <details>\n      <summary><h3>Siapa yang membuat alih aksara Jawa ini\?</h3></summary>.*?</details>', s, re.S).group(0)
baru_pembuat = lama_pembuat.replace('Siapa yang membuat alih aksara Jawa ini?', PEMBUAT_TANYA).replace(
    'yang juga membuat alat alih aksara dan font untuk aksara Nusantara lain di',
    'yang juga membuat alih aksara ' + ', '.join(f'<a href="../{k}/">{n}</a>' for k, n in [
        ('sunda', 'Sunda'), ('jawa', 'Jawa'), ('kawi', 'Kawi'), ('bali', 'Bali'), ('batak', 'Batak'), ('rejang', 'Rejang'), ('lontara', 'Lontara'),
        ('burung', 'Burung'), ('jawi', 'Jawi'), ('minang', 'Minangkabau'), ('pallawa', 'Pallawa'), ('incung', 'Incung'), ('bima', 'Bima'),
        ('kanayatn', 'Kanayatn'), ('bilang', 'Bilang-bilang'), ('sumbawa', 'Sumbawa'), ('sunda-kuno', 'Sunda Kuno'), ('lota', 'Lota'), ('gayo', 'Gayo')]) + ', dan <a href="../alifuru/">Alifuru</a>, serta font')
assert baru_pembuat != lama_pembuat
TANYA_HTML = f'''<section class="tanya" id="tanya"><div class="wrap">
  <div class="judul">
    <h2>Tanya jawab seputar aksara Iban</h2>
    <span class="aks" aria-hidden="true">{TANYA_A}</span>
  </div>
  <div class="daftar-tanya">
{chr(10).join(daftar)}
{baru_pembuat}
  </div>
</div></section>'''
potong('<section class="tanya" id="tanya"><div class="wrap">', '</div></section>', TANYA_HTML)
rep('</body>', '''<script>
{
  const buka = () => { if (location.hash === '#belum-unicode') document.getElementById('belum-unicode').open = true; };
  addEventListener('hashchange', buka); buka();
  document.addEventListener('click', e => { if (e.target.closest('a[href="#belum-unicode"]')) document.getElementById('belum-unicode').open = true; });
}
</script>
</body>''')

# JSON-LD
ld_awal = s.index('<script type="application/ld+json">') + len('<script type="application/ld+json">')
ld_akhir = s.index('</script>', ld_awal)
ld = json.loads(s[ld_awal:ld_akhir])
for node in ld['@graph']:
    if node['@type'] == 'Person':
        node['url'] = 'https://aksara.terus.in/iban/'; node['image'] = 'https://aksara.terus.in/iban/ikon/mahesa.jpg'
    if node['@type'] == 'WebApplication':
        node['@id'] = 'https://aksara.terus.in/iban/#aplikasi'; node['name'] = 'Alih Aksara Iban'
        node['url'] = 'https://aksara.terus.in/iban/'; node['description'] = DESK; node['image'] = 'https://aksara.terus.in/iban/og.png'
        node['featureList'] = ['Alih aksara Latin ke aksara Iban (Dunging)', 'Alih aksara Iban ke Latin', '59 simbol: konsonan, vokal, dan rima',
                               'Uraian tiap simbol', 'Editor gambar aksara Iban', 'Kata-kata budaya Iban', 'Font Batang Ai']
    if node['@type'] == 'FAQPage':
        node['@id'] = 'https://aksara.terus.in/iban/#tanya'
        node['mainEntity'] = [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': t}} for q, t, _ in FAQ] + [
            {'@type': 'Question', 'name': PEMBUAT_TANYA, 'acceptedAnswer': {'@type': 'Answer', 'text': PEMBUAT_TEKS}}]
s = s[:ld_awal] + '\n' + json.dumps(ld, ensure_ascii=False, indent=1) + '\n' + s[ld_akhir:]

# ---------------- Footer ----------------
rep('<div class="pamit aks" lang="jv-Java">ꦩꦠꦸꦂ ꦤꦸꦮꦸꦤ꧀<small>Matur nuwun</small></div>\n    <p class="nuhun">kepada Allah dan semua pihak yang mendukung project ini.</p>',
    f'<div class="pamit aks" lang="{LANG}">{TERIMA}<small>Terima kasih</small></div>\n    <p class="nuhun">kepada Allah dan semua pihak yang mendukung project ini.</p>')
rep('Aksara Jawa di halaman ini ditampilkan dengan font <a href="https://fonts.google.com/noto/specimen/Noto+Sans+Javanese">Noto Sans Javanese</a> (SIL Open Font License 1.1).\n    Ingin menulis aksara lain? Buka <a href="../sunda/">alih aksara Sunda</a>, <a href="../kawi/">alih aksara Kawi</a>, <a href="../bali/">alih aksara Bali</a>, <a href="../batak/">alih aksara Batak</a>, <a href="../rejang/">alih aksara Rejang</a>, <a href="../lontara/">alih aksara Lontara</a>, atau lihat semua aksara di <a href="../">aksara.terus.in</a>.',
    'Aksara Iban di halaman ini ditampilkan dengan font <a href="fonts/BatangAi-Regular.ttf" download>Batang Ai</a> (SIL Open Font License 1.1) di Area Penggunaan Pribadi Unicode.\n    Ingin menulis aksara lain? Buka alih aksara <a href="../kanayatn/">Kanayatn</a>, <a href="../alifuru/">Alifuru</a>, <a href="../gayo/">Gayo</a>, <a href="../jawi/">Jawi</a>, <a href="../batak/">Batak</a>, <a href="../lontara/">Lontara</a>, <a href="../sunda/">Sunda</a>, <a href="../jawa/">Jawa</a>, atau lihat semua aksara di <a href="../">aksara.terus.in</a>.')
rep('<small class="kredit">Font Noto Sans Javanese © The Noto Project Authors, SIL Open Font License 1.1.</small>',
    '<small class="kredit">Font Batang Ai © 2026 Mahesa Muhammad Elba, SIL Open Font License 1.1.</small>')
s = s.replace('Tulis%20aksara%20Jawa%20lengkap%20dengan%20pasangannya', 'Tulis%20aksara%20Iban%20(Dunging)%20dari%20Sarawak')
s = s.replace('aksara.terus.in%2Fjawa%2F', 'aksara.terus.in%2Fiban%2F')

# ---------------- Editor gambar ----------------
s = s.replace('AksaraJawa', 'AksaraIban')
rep('<p class="isi">Teks yang disalin ke WhatsApp atau Instagram biasanya kehilangan pasangannya.', '<p class="isi">Aksara Iban belum ada di Unicode, jadi teks yang disalin ke WhatsApp atau Instagram tampil kotak-kotak. Agar tetap berbentuk aksara Iban,')
rep('Agar tetap berbentuk aksara Iban, Jadikan gambar saja:', 'Agar tetap berbentuk aksara Iban, jadikan gambar:')
rep("garisSumber.forEach(runs => baris.push({ runs: runs.map(r => ({ t: r.t.replace(/\\^/g, ''), font: huruf(r) })),",
    "garisSumber.forEach(runs => baris.push({ runs: runs.map(r => ({ t: AksaraIban.latinRapi(r.t), font: huruf(r) })),")
rep("src: 'Sugeng rawuh', jenis: 'aksara'", "src: 'Iban', jenis: 'aksara'")
rep("st.lapis.push(lapisBaru({ src: 'Sugeng rawuh',", "st.lapis.push(lapisBaru({ src: 'Gawai Dayak',")
rep("lapisBaru({ src: 'Alon-alon\\nwaton kelakon.', jenis: 'dua', ukuran: 96, ukuranLatin: 34, y: .46 })",
    "lapisBaru({ src: 'Agi idup\\nagi ngelaban', jenis: 'dua', ukuran: 80, ukuranLatin: 32, y: .46 })")
rep("pasangan: true, spasi: false, manual: false", "pasangan: true, spasi: true, manual: false")
rep("  const HURUF_POLA = 'ꦲꦤꦕꦫꦏꦢꦠꦱꦮꦭꦥꦝꦗꦪꦚꦩꦒꦧꦛꦔ';", "  const HURUF_POLA = '" + ''.join('\\u%04X' % c for c in range(0xE1C0, 0xE1D0)) + "';")
s = s.replace("measureText('ꦗ')", f"measureText('{KA}')").replace("ctx.fillText('ꦗ',", f"ctx.fillText('{KA}',")
rep("const KETERANGAN = 'Ditulis dengan aksara Jawa di aksara.terus.in/jawa';", "const KETERANGAN = 'Ditulis dengan aksara Iban di aksara.terus.in/iban';")
rep("document.fonts.load('400 100px \"Aksara Iban\"', 'ꦗꦮ'),", f"document.fonts.load('400 100px \"Aksara Iban\"', '{KA}'),")
rep("document.fonts.load('700 100px \"Aksara Iban\"', 'ꦗ'),", f"document.fonts.load('700 100px \"Aksara Iban\"', '{KA}'),")
rep('<button type="button" id="g-tik-swara" class="aks" title="Aksara murda/swara untuk kata ini" aria-label="Tulis kata ini dengan aksara murda atau swara">ꦄ</button>', '')
potong("  $('g-tik-swara').addEventListener('click',", "\n", '')

# Sisa: judul, teks umum
s = s.replace('Alih aksara Jawa', 'Alih aksara Iban').replace('alih aksara Jawa ini', 'alih aksara Iban ini')
s = s.replace('* https://aksara.terus.in/jawa', '* https://aksara.terus.in/iban')
s = s.replace('aksara Jawa', 'aksara Iban').replace('Aksara Jawa', 'Aksara Iban')
s = s.replace('aksara <a href="../jawa/">Iban</a>', 'aksara <a href="../jawa/">Jawa</a>')
s = s.replace('lang="jv-Java"', f'lang="{LANG}"')

# Pemenggalan baris di editor (tulisan selalu berspasi, jadi aturan suku kata tidak terpakai)
rep('const LEKAT = /[\\uA9C0\\u{11F42}\\u{11F02}]/u;', 'const LEKAT = /\\uE1BF/u;')
rep('&& !LEKAT.test(akhir)) kata.push(', '&& !LEKAT.test(g)) kata.push(')

rep('<span class="aks" aria-hidden="true">ꦒꦩ꧀ꦧꦂ</span> Bagikan ke media sosial', f'<span class="aks" aria-hidden="true">{GAMBAR_A}</span> Bagikan ke media sosial')
rep("'%cꦲꦏ꧀ꦱꦫ ꦗꦮ%c", f"'%c{JUDUL}%c")
rep('/* Paribasan */', '/* Kepala bagian kata Iban */')
sisa = re.findall('[ꦀ-꧟]+', s)
assert not sisa, ('masih ada aksara Jawa', sisa[:10])
import motif
rep('h3 small{margin-left:auto;font:400 13px var(--sans);color:var(--soft)}',
    'h3 small{margin-left:auto;font:400 13px var(--sans);color:var(--soft)}\nh3 .aks{flex-shrink:0}\n@media (max-width:640px){h3:has(small){flex-wrap:wrap;row-gap:4px}h3 small{flex-basis:100%;margin-left:0}}')
s = motif.pasang(s, 'iban', '#22140f')
# Ejaan Iban tidak memakai é: tombol sisip é disembunyikan
rep('.lead{', '.lead a{color:var(--aksen)}\n#tik-e,#tik-e-hp{display:none!important}\n.lead{')
assert not re.search(r'AksaraAlifuru|Nunusaku-Regular|E180-E1AA|Maluku|salawaku|Salawaku|C_CINTA|C_10', s), 'sisa Alifuru'
# Kalimat pembuat diseragamkan: tidak mendaftar aksara satu per satu agar tidak usang setiap ada aksara baru
def _seragam_pembuat(s):
    import re as _re
    return _re.sub(r'yang juga membuat .*?\.(?=[\s"<])', lambda m: ('yang juga membuat alat alih aksara dan font untuk aksara Nusantara lain di <a href="/">aksara.terus.in</a>.' if '<' in m.group(0) else 'yang juga membuat alat alih aksara dan font untuk aksara Nusantara lain di aksara.terus.in.'), s)

# Tautan ke halaman Belajar
rep('<li class="teks"><a href="dokumen/">Dokumen</a></li>', '<li class="teks"><a href="dokumen/">Dokumen</a></li><li class="teks"><a href="belajar/">Belajar</a></li>')
rep('<a href="#tanya">Tanya jawab</a><a class="ganti-basa"', '<a href="#tanya">Tanya jawab</a><a href="belajar/">Belajar</a><a class="ganti-basa"')
rep('Klik simbol untuk menambahkannya ke kotak Latin.</p>', 'Klik simbol untuk menambahkannya ke kotak Latin.</p>' + '\n    <p class="cat">Ingin belajar dari dasar? Ikuti <a href="belajar/">4 pelajaran aksara Iban</a>, lengkap dengan latihan.</p>')
s = _seragam_pembuat(s)
open(TUJUAN, 'w').write(s)
import versi
versi.pasang()
print('selesai', len(s))
