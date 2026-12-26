# Alih Aksara Iban

Kode sumber situs **[aksara.terus.in/iban](https://aksara.terus.in/iban/)**: alat gratis untuk menulis aksara Iban (Dunging, Urup Iban) dari Sarawak.

Aksara Iban diciptakan Dunging anak Gunggu (1904–1985) pada 1947 dan disederhanakan menjadi 59 simbol pada 1962. Sistemnya semi-suku kata:

- 16 simbol konsonan (ba cha da ga ja ka la ma na nga nya pa ra sa ta ya) dibaca sebagai konsonan mati;
- vokal ditulis tersendiri: a, e (untuk bunyi i), uw (untuk bunyi u), o;
- vokal yang ditutup konsonan ditulis dengan satu simbol rima: an, at, ai, au, ong, dan seterusnya;
- pepet (e) tidak ditulis.

Contohnya dari naskah *Pantun Iban Lenyau Surat*: PANTUN = pa·an·ta·un, IBAN = e·ba·an, LENYAU = la·nya·au, SURAT = sa·uw·ra·at.

Beberapa aturan adalah buatan situs ini, karena tidak ada tata tulis lengkap yang bisa dirujuk. Vokal + konsonan tanpa simbol rima ditulis vokal lalu konsonan. Pepet di awal kata ditulis dengan simbol e. w ditulis uw dan h di depan vokal tidak ditulis. f, v, z, q, x ditulis p, b, j, k, ks. Simbol ei, eig, ein, eix, dan oug belum jelas bunyinya, jadi tidak dipakai otomatis.

Aksara Iban **belum ada di Unicode**. Simbolnya ditaruh di Area Penggunaan Pribadi (Private Use Area) dan hanya tampil dengan font **Batang Ai** buatan situs ini.

- **Alih aksara**: ubah tulisan Latin ke aksara Iban dan sebaliknya.
- **Editor gambar**: jadikan tulisan sebagai gambar untuk media sosial.
- **Dokumen**: tulis dokumen beraksara Iban, sisipkan gambar, lalu cetak atau simpan PDF.
- **Kata-kata Iban**: ucapan, pesta, kain, rumah, burung, dan ungkapan Iban.

## Font Batang Ai

| Kode | Isi |
|---|---|
| U+E1C0–U+E1CF | 16 konsonan: ba cha da ga ja ka la ma na nga nya pa ra sa ta ya |
| U+E1D0–U+E1FA | 43 vokal dan rima, urutan bagan resmi: a ah ai ak al am an ang ao ap ar as at au e ei eig ein eix ek eng ieh iem ieng il ip ir is it o oh oi ok om ong op or oug ul un us ut uw |

Bentuknya mengikuti bagan resmi "URUP IBAN" (Dunging ak Gunggu; Bromeley Philip, UiTM Sarawak), digambar ulang dengan goresan bulat. Fontnya dibangun oleh `_alat/buat-font.py` dengan FontForge (`fontforge -lang=py -script _alat/buat-font.py`). Rentang U+E1C0 dipilih agar tidak bertabrakan dengan font Tambo Alam (U+E000), Adil Talino (U+E100–U+E12F), Lut Tawar (U+E140–U+E15F), dan Nunusaku (U+E180–U+E1AA). Nama font diambil dari Batang Ai, sungai di kawasan Lubok Antu, Sarawak.

## Cara kerja

Situs ini hanya berisi HTML, CSS, dan JavaScript biasa. Mesin alih aksara ada di `transliterasi.js` (`AksaraIban.alihAksara(teks)`, `AksaraIban.analisis(teks)`, `AksaraIban.balik(aksara)`). `index.html` dibangun oleh `_alat/buat-iban.py` dari halaman [Alih Aksara Jawa](https://github.com/mahessassin/jawa), dan `dokumen/index.html` oleh `_alat/buat-dokumen.py` dari halaman Dokumen [Alih Aksara Kawi](https://github.com/mahessassin/kawi). Ubah skrip itu, jangan berkas HTML-nya langsung. Semua pengolahan teks terjadi di browser pengguna.

## Lisensi

- **Kode program**: MIT
- **Materi dan tulisan**: CC BY-NC-SA 4.0
- **Font Batang Ai**: SIL Open Font License 1.1

Rinciannya ada di [LICENSE](LICENSE).

Dibuat oleh **Mahesa Muhammad Elba**.
