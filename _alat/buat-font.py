# Membuat font "Batang Ai" untuk aksara Iban (Dunging, Urup Iban) dari Sarawak.
# Aksara ini belum ada di Unicode. Ke-59 simbolnya disimpan di Private Use Area U+E1C0–U+E1FA
# (tidak bertabrakan dengan Tambo Alam U+E000, Adil Talino U+E100–U+E12F, Lut Tawar U+E140–U+E15F,
# dan Nunusaku U+E180–U+E1AA).
# Urutan mengikuti bagan resmi "URUP IBAN" (Dunging anak Gunggu; Bromeley Philip, UiTM Sarawak):
# 16 konsonan, lalu 43 simbol vokal dan rima. Bentuknya digambar ulang dengan goresan bulat.
# Nama font diambil dari Batang Ai, sungai di kawasan Lubok Antu, Sarawak, tempat Dunging berasal.
# Jalankan: fontforge -lang=py -script _alat/buat-font.py
import fontforge, os, math, json

AKAR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
TEBAL = 46
SISI = 60
T = 600          # tinggi simbol (alas 0, puncak 600)

f = fontforge.font()
f.encoding = 'UnicodeFull'
f.fontname, f.familyname, f.fullname = 'BatangAi-Regular', 'Batang Ai', 'Batang Ai Regular'
f.copyright = 'Copyright 2026 Mahesa Muhammad Elba. Licensed under the SIL Open Font License 1.1.'
f.version = '0.1'
f.em = 1000
f.ascent, f.descent = 800, 200
f.os2_winascent, f.os2_windescent = 900, 260
f.hhea_ascent, f.hhea_descent = 900, -260
f.os2_typoascent, f.os2_typodescent, f.os2_typolinegap = 800, -200, 0


def O(cx, cy, rx, ry=None):
    ry = ry or rx
    k = 0.5523
    return [(cx, cy + ry), ('c', cx + k * rx, cy + ry, cx + rx, cy + k * ry, cx + rx, cy), ('c', cx + rx, cy - k * ry, cx + k * rx, cy - ry, cx, cy - ry),
            ('c', cx - k * rx, cy - ry, cx - rx, cy - k * ry, cx - rx, cy), ('c', cx - rx, cy + k * ry, cx - k * rx, cy + ry, cx, cy + ry)]


def L(*p):
    return list(p)


def busur(cx, cy, r, a0, a1, n=24, ry=None):
    ry = ry or r
    return [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cy + ry * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]


def sudut_bawah_kiri(x, y_atas, x_kanan, r=50):
    """Garis tegak di x dari y_atas turun, membelok bulat ke kanan sepanjang alas sampai x_kanan."""
    return [(x, y_atas), (x, r), ('c', x, r * .45, x + r * .45, 0, x + r, 0), (x_kanan, 0)]


def sudut_bawah_kanan(x, y_atas, x_kiri, r=50):
    """Garis tegak di x dari y_atas turun, membelok bulat ke kiri sepanjang alas sampai x_kiri."""
    return [(x, y_atas), (x, r), ('c', x, r * .45, x - r * .45, 0, x - r, 0), (x_kiri, 0)]


def lengkung_n(x0, x1, y_bahu, y_kaki=0):
    """Huruf n: dua kaki dengan bahu melengkung."""
    h = (x1 - x0) * .55
    return [(x0, y_kaki), (x0, y_bahu - h), ('c', x0, y_bahu + h * .25, x1, y_bahu + h * .25, x1, y_bahu - h), (x1, y_kaki)]


def mangkuk_kanan(x, y_atas, y_bawah, lebar):
    """Mangkuk seperti huruf P yang menempel di garis tegak x."""
    return [(x, y_atas), ('c', x + lebar * 1.3, y_atas, x + lebar * 1.3, y_bawah, x, y_bawah)]


# nama: (goresan, titik [(x, y, r)])
S = {}
# ---------- 16 konsonan ----------
S['ba'] = ([L((170, T), (0, T)) + sudut_bawah_kiri(0, T, 190)[1:], O(110, 92, 62, 70)], [])
S['cha'] = ([L((0, T), (70, T), (70, 0)), [(70, 380), ('c', 90, 500, 250, 500, 250, 380), (250, 0)]], [])
S['da'] = ([O(120, 420, 100, 120), [(220, 420), (220, 80), ('c', 220, 20, 180, 0, 130, 0), ('c', 80, 0, 40, 10, 10, 40)]], [])
S['ga'] = ([[(120, T), (120, 60), ('c', 120, 15, 95, 0, 60, 0), ('c', 25, 0, 0, 15, 0, 60), (0, T), (250, T), (250, 0)]], [])
S['ja'] = ([L((0, T), (210, T)), L((210, 450), (0, 450), (0, 0), (210, 0))], [])
S['ka'] = ([L((20, T), (240, T)), L((240, 520), (0, 440), (240, 360)), lengkung_n(30, 240, 300)], [])
S['la'] = ([L((40, 0), (40, T)), L((115, 0), (115, T)), L((0, 470), (115, 470)), mangkuk_kanan(115, T, 420, 110)], [])
S['ma'] = ([L((0, T), (80, T), (100, 470)), lengkung_n(100, 250, 470)], [])
S['na'] = ([sudut_bawah_kiri(0, T, 240), L((0, 320), (240, 320)), L((120, T), (120, 320)), L((240, T), (240, 320))], [])
S['nga'] = ([[(220, 540), ('c', 140, 620, 0, 590, 0, 470), ('c', 0, 380, 100, 340, 210, 340), (210, 0), (40, 0)]], [])
S['nya'] = ([[(0, T), (0, 450), ('c', 0, 370, 100, 330, 220, 330)], L((220, T), (220, 0), (40, 0), (0, 50))], [])
S['pa'] = ([L((0, T), (220, T), (220, 400), (0, 400)), L((110, 400), (110, 0)), L((0, 0), (230, 0))], [])
S['ra'] = ([O(55, 535, 52), lengkung_n(107, 260, 500)], [])
S['sa'] = ([L((220, 330), (0, 330), (0, T), (220, T), (220, 0), (0, 0))], [])
S['ta'] = ([L((0, 440), (0, T), (240, T)), L((125, T), (125, 0))], [])
S['ya'] = ([L((240, T), (120, T), (120, 0), (0, 0)), L((0, T), (0, 320), (240, 320), (240, 0))], [])

# ---------- 43 vokal dan rima ----------
S['a'] = ([L((0, 0), (210, 0), (210, T), (0, 0))], [])
S['ah'] = ([L((0, 0), (230, 0)), [(0, 0), (160, 400), ('c', 215, 540, 15, 540, 70, 400), (230, 0)]], [])
S['ai'] = ([sudut_bawah_kiri(0, T, 210), L((0, 300), (120, 300), (120, 400))], [])
S['ak'] = ([L((100, T), (0, 320), (230, 320)), L((160, T), (160, 0)), L((30, 0), (230, 0))], [])
S['al'] = ([L((250, T), (150, T), (150, 0), (0, 0)), L((60, 0), (60, 190))], [])
S['am'] = ([L((210, T), (0, T), (0, 0), (210, 0)), L((150, T), (150, 450))], [])
S['an'] = ([L((0, T), (150, T), (150, 470)), L((0, 0), (0, 470), (230, 470), (230, 0))], [])
S['ang'] = ([L((0, T), (230, T), (0, 0), (230, 0), (0, T))], [])
S['ao'] = ([sudut_bawah_kiri(0, T, 230), [(0, 300), ('c', 90, 230, 230, 280, 230, 420), ('c', 230, 560, 60, 570, 0, 460)]], [])
S['ap'] = ([L((90, T), (240, T)), sudut_bawah_kanan(170, T, 0), L((0, 300), (170, 300))], [])
S['ar'] = ([L((115, T), (115, 0)), L((0, 0), (230, 0)), L((0, 330), (115, 330)), [(115, 520), ('c', 200, 540, 240, 470, 200, 400)]], [])
S['as'] = ([L((20, T), (240, T)), [(240, T), (240, 90), ('c', 240, 0, 140, 0, 130, 100), ('c', 120, 0, 20, 0, 20, 90), (20, 400)]], [])
S['at'] = ([sudut_bawah_kiri(60, T, 230), L((0, 400), (170, 400))], [])
S['au'] = ([L((0, 0), (0, T), (210, T), (210, 420))], [])
S['e'] = ([L((50, 420), (50, 0))], [(50, 565, 34)])
S['ei'] = ([[(160, 490), ('c', 120, 570, 0, 560, 0, 470), ('c', 0, 390, 90, 360, 210, 360), (210, 0), (10, 0)], O(110, 480, 40)], [])
S['eig'] = ([L((220, T), (0, 320), (220, 280)), [(220, T), (220, 90), ('c', 220, 0, 110, 0, 20, 50)]], [])
S['ein'] = ([[(0, 0), (0, 300), ('c', 0, 450, 180, 450, 180, 300)], L((180, T), (180, 0))], [])
S['eix'] = ([O(90, 440, 85, 95), L((190, 520), (190, 0))], [])
S['ek'] = ([L((150, T), (250, T)), sudut_bawah_kanan(180, T, 20), [(80, 440), ('c', 120, 440, 120, 500, 80, 500), ('c', 30, 500, 20, 430, 50, 400), ('c', 90, 360, 150, 380, 150, 460)]], [])
S['eng'] = ([L((0, 0), (115, T), (230, 0))], [])
S['ieh'] = ([O(100, 450, 90, 110), L((160, 360), (160, 0))], [])
S['iem'] = ([L((60, T), (210, T), (210, 0), (0, 0)), L((40, 300), (150, 300), (130, 200))], [])
S['ieng'] = ([L((0, T), (0, 330), (210, 330)), sudut_bawah_kanan(210, T, 0)], [])
S['il'] = ([L((160, T), (160, 0)), L((0, 0), (240, 0))], [])
S['ip'] = ([L((70, 0), (70, 430)), L((140, 0), (140, T)), mangkuk_kanan(140, T, 410, 100), [(70, 430), ('c', 10, 460, 10, 570, 50, T)]], [])
S['ir'] = ([sudut_bawah_kiri(0, T, 220), L((220, T), (220, 330), (90, 330))], [])
S['is'] = ([L((115, T), (115, 0)), L((0, 0), (230, 0)), L((0, 420), (115, 420)), O(175, 300, 58)], [])
S['it'] = ([O(60, 440, 50), L((60, 390), (60, 0))], [(60, 570, 34)])
S['o'] = ([[(40, T), (200, T), ('c', 222, T, 240, 582, 240, 560), (240, 40), ('c', 240, 18, 222, 0, 200, 0), (40, 0), ('c', 18, 0, 0, 18, 0, 40),
            (0, 560), ('c', 0, 582, 18, T, 40, T)], L((120, T), (120, 0)), L((0, 300), (240, 300))], [])
S['oh'] = ([busur(120, 420, 120, 0, 180, 20), L((0, 420), (240, 420)), L((120, 420), (120, 0)), L((30, 0), (210, 0))], [])
S['oi'] = ([L((0, 0), (0, 320), (240, 320), (240, 0)), L((120, 320), (120, T))], [])
S['ok'] = ([L((230, T), (0, T)) + sudut_bawah_kiri(0, T, 230)[1:], O(140, 440, 58)], [])
S['om'] = ([L((0, T), (210, T), (210, 0), (0, 0)), L((20, 300), (210, 300))], [])
S['ong'] = ([L((0, T), (80, T), (80, 0)), mangkuk_kanan(80, 570, 370, 130)], [])
S['op'] = ([L((0, T), (80, T), (80, 0)), [(80, 300), ('c', 170, 330, 230, 430, 220, 560)], [(80, 300), ('c', 170, 270, 240, 150, 240, 0)]], [])
S['or'] = ([sudut_bawah_kiri(0, T, 230), L((0, 330), (230, 330)), L((115, 330), (115, 180))], [])
S['oug'] = ([[(0, T), (0, 110), ('c', 0, 0, 230, 0, 230, 110), (230, T)], L((0, 360), (230, 360))], [])
S['ul'] = ([L((250, T), (160, T), (160, 0), (0, 0)), O(85, 95, 60, 70)], [])
S['un'] = ([L((0, T), (0, 0))], [])
S['us'] = ([sudut_bawah_kiri(0, T, 230), L((0, 300), (230, 300), (230, 450))], [])
S['ut'] = ([L((0, 480), (0, T), (230, T), (170, 0))], [])
S['uw'] = ([L((110, T), (0, 0), (230, 0))], [])

KONSONAN = ['ba', 'cha', 'da', 'ga', 'ja', 'ka', 'la', 'ma', 'na', 'nga', 'nya', 'pa', 'ra', 'sa', 'ta', 'ya']
VOKAL_RIMA = ['a', 'ah', 'ai', 'ak', 'al', 'am', 'an', 'ang', 'ao', 'ap', 'ar', 'as', 'at', 'au', 'e', 'ei', 'eig', 'ein', 'eix', 'ek', 'eng',
              'ieh', 'iem', 'ieng', 'il', 'ip', 'ir', 'is', 'it', 'o', 'oh', 'oi', 'ok', 'om', 'ong', 'op', 'or', 'oug', 'ul', 'un', 'us', 'ut', 'uw']
URUTAN = KONSONAN + VOKAL_RIMA
assert len(URUTAN) == 59 and set(URUTAN) == set(S), set(S) ^ set(URUTAN)


SX, SY = 1.4, 0.86   # bagan asli lebih gemuk: lebarkan dan pendekkan sedikit


def skala(gores):
    out = []
    for t in gores:
        if t[0] == 'c': out.append(('c', t[1] * SX, t[2] * SY, t[3] * SX, t[4] * SY, t[5] * SX, t[6] * SY))
        else: out.append((t[0] * SX, t[1] * SY))
    return out


def gambar(g, jalur):
    jalur = [skala(j) for j in jalur]
    pen = g.glyphPen()
    for gores in jalur:
        if not gores: continue
        x0, y0 = gores[0]; pen.moveTo((x0, y0))
        for t in gores[1:]:
            if t[0] == 'c': pen.curveTo((t[1], t[2]), (t[3], t[4]), (t[5], t[6]))
            else: pen.lineTo(t)
        pen.endPath()
    pen = None
    g.stroke('circular', TEBAL, 'round', 'round')
    g.removeOverlap()


def titik(g, x, y, r):
    pen = g.glyphPen(replace=False); k = r * 0.5523
    pen.moveTo((x, y + r)); pen.curveTo((x + k, y + r), (x + r, y + k), (x + r, y)); pen.curveTo((x + r, y - k), (x + k, y - r), (x, y - r))
    pen.curveTo((x - k, y - r), (x - r, y - k), (x - r, y)); pen.curveTo((x - r, y + k), (x - k, y + r), (x, y + r)); pen.closePath()
    pen = None


for i, nama in enumerate(URUTAN):
    jalur, titik_ = S[nama]
    g = f.createChar(0xE1C0 + i, 'iban.' + nama)
    gambar(g, jalur)
    for x, y, r in titik_:
        titik(g, x * SX, y * SY, r)
    g.removeOverlap(); g.correctDirection()
    g.left_side_bearing = SISI; g.right_side_bearing = SISI

sp = f.createChar(0x20, 'space'); sp.width = 320
nb = f.createChar(0xA0, 'nbspace'); nb.width = 320

json.dump({'%04X' % g.unicode: g.width for g in f.glyphs() if g.unicode > 0}, open(os.path.join(AKAR, '_alat', 'lebar.json'), 'w'))
os.makedirs(os.path.join(AKAR, 'fonts'), exist_ok=True)
f.generate(os.path.join(AKAR, 'fonts', 'BatangAi-Regular.ttf'))
f.generate(os.path.join(AKAR, 'fonts', 'BatangAi-Regular.woff2'))
print('selesai', len([g for g in f.glyphs() if g.isWorthOutputting()]), 'glif')
