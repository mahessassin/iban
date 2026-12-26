/*!
 * Alih aksara Iban: mesin alih aksara Latin ⇄ aksara Iban (Dunging, Urup Iban) dari Sarawak
 * © 2026 Mahesa Muhammad Elba
 * https://aksara.terus.in/iban
 */
// Aksara Iban (Urup Iban) diciptakan Dunging anak Gunggu pada 1947 dan disederhanakan menjadi 59 simbol pada 1962.
// Sistemnya semi-suku kata:
//  • 16 simbol konsonan (ba cha da ga ja ka la ma na nga nya pa ra sa ta ya) dibaca sebagai konsonan mati;
//  • vokal ditulis tersendiri: a, e (dipakai untuk i), uw (untuk u), o;
//  • vokal yang ditutup konsonan akhir ditulis dengan satu simbol rima: an, at, ai, au, ong, ...;
//  • pepet (e) tidak ditulis.
// Contoh dari naskah "Pantun Iban Lenyau Surat": PANTUN = pa·an·ta·un, IBAN = e·ba·an, LENYAU = la·nya·au,
// SURAT = sa·uw·ra·at. Aksara ini BELUM ada di Unicode: simbolnya di Area Penggunaan Pribadi U+E1C0–U+E1FA
// dan hanya tampil dengan font Batang Ai. Angka dan tanda baca tetap Latin.
(function (root) {
  const KONSONAN = ['ba', 'cha', 'da', 'ga', 'ja', 'ka', 'la', 'ma', 'na', 'nga', 'nya', 'pa', 'ra', 'sa', 'ta', 'ya'];
  const VOKAL_RIMA = ['a', 'ah', 'ai', 'ak', 'al', 'am', 'an', 'ang', 'ao', 'ap', 'ar', 'as', 'at', 'au', 'e', 'ei', 'eig', 'ein', 'eix', 'ek', 'eng',
    'ieh', 'iem', 'ieng', 'il', 'ip', 'ir', 'is', 'it', 'o', 'oh', 'oi', 'ok', 'om', 'ong', 'op', 'or', 'oug', 'ul', 'un', 'us', 'ut', 'uw'];
  const SIMBOL = {};
  [...KONSONAN, ...VOKAL_RIMA].forEach((n, i) => { SIMBOL[n] = String.fromCharCode(0xE1C0 + i); });
  // Konsonan Latin → nama simbol
  const K = { b: 'ba', c: 'cha', ch: 'cha', d: 'da', g: 'ga', j: 'ja', k: 'ka', l: 'la', m: 'ma', n: 'na', ng: 'nga', ny: 'nya', p: 'pa', r: 'ra', s: 'sa', t: 'ta', y: 'ya' };
  // Huruf yang tidak punya simbol
  const SERAPAN = { f: 'p', v: 'b', z: 'j', q: 'k', x: 'ks' };
  // Vokal tunggal → simbol (pepet tidak ditulis)
  const V = { a: 'a', i: 'e', u: 'uw', o: 'o', é: 'e' };
  // Vokal + penutup suku → simbol rima. Hanya yang ada di bagan; selebihnya ditulis vokal + konsonan.
  const RIMA = {
    a: { h: 'ah', i: 'ai', k: 'ak', l: 'al', m: 'am', n: 'an', ng: 'ang', o: 'ao', p: 'ap', r: 'ar', s: 'as', t: 'at', u: 'au' },
    i: { l: 'il', p: 'ip', r: 'ir', s: 'is', t: 'it', h: 'ieh', m: 'iem', ng: 'ieng' },
    ie: { h: 'ieh', m: 'iem', ng: 'ieng' },
    e: { k: 'ek', ng: 'eng' },
    u: { l: 'ul', n: 'un', s: 'us', t: 'ut' },
    o: { h: 'oh', i: 'oi', k: 'ok', m: 'om', ng: 'ong', p: 'op', r: 'or' }
  };
  const VOKAL = 'aiueoé';
  const ABJAD = Object.keys(K).filter(k => k !== 'c');

  function siapkan(teks) {
    return String(teks).normalize('NFC')
      .replace(/[èêë]/g, 'é').replace(/[ÈÊË]/g, 'É')
      .replace(/[əƏ]/g, 'e').replace(/[ŋŊ]/g, 'ng').replace(/[ɲƝ]/g, 'ny')
      .replace(/[’‘`]/g, "'");
  }
  const latinRapi = t => t.replace(/\^/g, '');

  // Pecah kata menjadi satuan bunyi: ng, ny, ch dihitung satu konsonan
  function satuan(kata) {
    return kata.toLowerCase().match(/ng|ny|ch|[\s\S]/g) || [];
  }
  const vokal = u => u.length === 1 && VOKAL.includes(u);
  const huruf = u => /^[a-zé]+$/.test(u);

  // Uraikan satu kata Latin menjadi segmen {a: aksara, l: bacaan Latin, k: keterangan}
  function uraiKata(asli) {
    const u = satuan(asli), seg = [];
    let pos = 0;   // posisi huruf dalam teks asli, untuk mengambil bacaan Latin apa adanya
    const ambil = n => { let len = 0; for (let j = 0; j < n; j++) len += u[i + j].length; const r = asli.substr(pos, len); pos += len; return r; };
    let i = 0;
    while (i < u.length) {
      const x = u[i];
      if (x === "'") { pos += 1; i++; continue; }   // tanda pemisah suku kata
      if (vokal(x)) {
        // Vokal: coba simbol rima bila penutupnya tidak diikuti vokal
        let v = x, lebar = 1;
        if (x === 'i' && u[i + 1] === 'e' && RIMA.ie[u[i + 2]] && !vokal(u[i + 3] || '')) { v = 'ie'; lebar = 2; }
        const tutup = u[i + lebar];
        const rima = RIMA[v] && tutup && RIMA[v][tutup];
        const sesudah = u[i + lebar + 1] || '';
        if (rima && !vokal(sesudah) && !(tutup.length === 1 && 'iuo'.includes(tutup) && vokal(sesudah))) {
          const l = ambil(lebar + 1);
          seg.push({ a: SIMBOL[rima], l, k: `simbol rima ${rima}` });
          i += lebar + 1; continue;
        }
        const l = ambil(1);
        if (x === 'e') {
          // Pepet tidak ditulis, kecuali di awal kata (ditulis dengan simbol e)
          if (i === 0) seg.push({ a: SIMBOL.e, l, k: 'pepet di awal kata, ditulis dengan simbol e' });
          else if (seg.length && seg[seg.length - 1].kons) { const s = seg[seg.length - 1]; s.l += l; s.k += ', pepet tidak ditulis'; }
          else seg.push({ a: '', l, k: 'pepet tidak ditulis' });
        } else {
          const n = V[x];
          seg.push({ a: SIMBOL[n], l, k: x === 'i' ? 'vokal i, ditulis dengan simbol e' : x === 'u' ? 'vokal u, ditulis dengan simbol uw' : x === 'é' ? 'vokal é, ditulis dengan simbol e' : `vokal ${x}` });
        }
        i++; continue;
      }
      if (K[x] || x === 'w' || x === 'h' || SERAPAN[x]) {
        const l = ambil(1);
        if (x === 'w') seg.push({ a: SIMBOL.uw, l, k: 'w tidak punya simbol, ditulis dengan simbol uw' });
        else if (x === 'h') seg.push({ a: '', l, k: 'h di sini tidak punya simbol (h hanya ada dalam rima ah, ieh, oh)' });
        else if (SERAPAN[x]) {
          const g = SERAPAN[x];
          seg.push({ a: [...g].map(h => SIMBOL[K[h]]).join(''), l, k: `${x} tidak ada, ditulis ${g}`, kons: true });
        } else seg.push({ a: SIMBOL[K[x]], l, k: `konsonan ${K[x]}`, kons: true });
        i++; continue;
      }
      const l = ambil(1);
      seg.push({ a: l, l, k: '' });
      i++;
    }
    return seg;
  }

  function analisis(teks) {
    const t = siapkan(teks).replace(/\^/g, '');
    const seg = [];
    for (const bagian of t.match(/[A-Za-zÉé']+|[^A-Za-zÉé']+/g) || []) {
      if (/[A-Za-zÉé]/.test(bagian)) seg.push(...uraiKata(bagian));
      else seg.push({ a: bagian, l: bagian, k: '' });
    }
    return seg;
  }

  function alihAksara(teks, opsi) {
    return analisis(teks, opsi).map(s => s.a).join('');
  }

  // Aksara → Latin. Pepet yang tidak ditulis tidak bisa dikembalikan.
  const BALIK = {};
  KONSONAN.forEach(n => { BALIK[SIMBOL[n]] = n === 'cha' ? 'ch' : n.slice(0, -1); });
  VOKAL_RIMA.forEach(n => { BALIK[SIMBOL[n]] = n; });
  Object.assign(BALIK, { [SIMBOL.e]: 'i', [SIMBOL.uw]: 'u', [SIMBOL.ieh]: 'ih', [SIMBOL.iem]: 'im', [SIMBOL.ieng]: 'ing' });
  function balik(teks) {
    const cs = [...String(teks).normalize('NFC')];
    const V0 = /^[aiueo]/, V1 = /[aiueo]$/;
    // Simbol uw di antara dua vokal dibaca w: ga·a·uw·ai → gawai
    const out = cs.map((c, j) => {
      const b = BALIK[c] ?? c;
      if (c === SIMBOL.uw && V1.test(BALIK[cs[j - 1]] || '') && V0.test(BALIK[cs[j + 1]] || '')) return 'w';
      return b;
    }).join('');
    return out.replace(/(^|[.!?]\s*|\n\s*)(\p{Ll})/gu, (m, a, b) => a + b.toUpperCase());
  }

  const TENTANG = Object.freeze({
    nama: 'Alih aksara Iban',
    pembuat: 'Mahesa Muhammad Elba',
    situs: 'https://aksara.terus.in/iban',
    hakCipta: '© 2026 Mahesa Muhammad Elba'
  });

  root.AksaraIban = { alihAksara, analisis, balik, siapkan, latinRapi, SIMBOL, KONSONAN, VOKAL_RIMA, RIMA, SERAPAN, ABJAD, TENTANG };
  if (typeof module !== 'undefined') module.exports = root.AksaraIban;
})(typeof window !== 'undefined' ? window : globalThis);
