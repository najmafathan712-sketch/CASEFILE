from flask import Flask, render_template_string, request, redirect, url_for, session, abort

app = Flask(__name__)
app.secret_key = "casefile-ganti-kunci-rahasia-ini"

# Seluruh tokoh dan perkara CASEFILE adalah fiksi.
CASES = [
    {
        "title": "MISTERI PIALA TERAKHIR", "type": "KEHILANGAN", "place": "Aula SMA Cakrawala",
        "time": "Jumat, 16.20 WIB",
        "brief": "Piala bergilir Festival Sains lenyap kurang dari satu jam sebelum penutupan acara. Lemari pajangan tidak rusak, tetapi kunci cadangannya tidak berada di tempat semula.",
        "report": "Panitia terakhir melihat piala setelah sesi foto pukul 15.45. Pada pukul 16.20, lemari sudah kosong. Hanya tiga orang tercatat berada di sekitar aula.",
        "scene": "Adegan 1|Aula masih ramai setelah sesi foto.;Adegan 2|Seseorang mendekati lemari piala.;Adegan 3|Gulungan kain dibawa keluar dari aula.;Adegan 4|Lemari ditemukan kosong dan serat kain tertinggal.",
        "people": [
            ("Raka Pradana", "Ketua panitia", "Mengaku sedang mengatur susunan acara di panggung."),
            ("Naya Putri", "Koordinator dekorasi", "Mengaku mengambil kain latar dari gudang."),
            ("Bima Aditya", "Petugas perlengkapan", "Memegang daftar peminjaman kunci aula.")
        ], "answer": "NAYA PUTRI",
        "levels": [
            ("PEMULA", [("CATATAN PENJAGA", "Penjaga melihat seseorang membawa gulungan kain besar keluar dari aula pukul 16.05."), ("FOTO PANGGUNG", "Dalam foto pukul 15.50, lemari piala masih terlihat tertutup.")], "Perhatikan siapa yang punya alasan membawa kain besar dan berada dekat aula."),
            ("PENYELIDIK", [("BUKU KUNCI", "Kunci gudang dekorasi dipinjam atas nama Naya pukul 15.58."), ("PESAN PANITIA", "Naya menulis bahwa ia perlu ruang kosong untuk menyimpan properti."), ("JEJAK KAIN", "Serat kain merah ditemukan tersangkut pada engsel lemari piala.")], "Hubungkan peminjaman gudang, pesan, dan serat kain."),
            ("AHLI", [("DAFTAR PROPERTI", "Gulungan kain merah milik tim dekorasi belum dikembalikan."), ("PEMERIKSAAN GUDANG", "Piala ditemukan tertutup kain merah di balik panel dekorasi."), ("KETERANGAN BERUBAH", "Naya awalnya mengatakan tidak masuk aula, lalu mengaku mengambil kain dari dekat lemari.")], "Lokasi piala dan keterangan yang berubah menguatkan satu rangkaian bukti.")
        ]
    },
    {
        "title": "SURAT TANPA PENGIRIM", "type": "PESAN MISTERIUS", "place": "Perpustakaan sekolah", "time": "Senin, 07.10 WIB",
        "brief": "Sebuah surat berisi petunjuk rahasia ditemukan di dalam buku yang belum dipinjam siapa pun. Surat itu menyebut kejadian yang belum diumumkan kepada siswa.",
        "report": "Pustakawan menemukan amplop terselip di ensiklopedia lama. Tulisan di dalamnya menyebut kode lemari arsip dan kalimat: 'Jangan percaya daftar yang ditempel.'",
        "scene": "Adegan 1|Perpustakaan mulai sepi setelah jam buka.;Adegan 2|Sebuah buku ensiklopedia ditarik dari rak arsip.;Adegan 3|Amplop terselip di antara halaman.;Adegan 4|Kode lemari arsip menjadi petunjuk berikutnya.",
        "people": [("Salsa Maharani", "Anggota klub literasi", "Sering membantu menata buku koleksi lama."), ("Dito Ramadhan", "Petugas majalah dinding", "Memiliki akses ke papan pengumuman."), ("Tara Anindya", "Asisten perpustakaan", "Membantu pustakawan mencatat arsip.")],
        "answer": "TARA ANINDYA",
        "levels": [
            ("PEMULA", [("KERTAS SURAT", "Surat ditulis di kertas inventaris perpustakaan."), ("BUKU PILIHAN", "Buku tempat surat ditemukan berada di rak arsip, bukan rak umum.")], "Pikirkan siapa yang biasa menangani arsip perpustakaan."),
            ("PENYELIDIK", [("CAP TANGGAL", "Kertas surat memiliki cap pemeriksaan arsip hari sebelumnya."), ("JADWAL PIKET", "Tara bertugas di ruang arsip setelah jam sekolah."), ("PAPAN PENGUMUMAN", "Dito memasang majalah dinding di gedung lain pada waktu yang sama.")], "Cocokkan asal kertas dengan jadwal orang yang memegang arsip."),
            ("AHLI", [("BUKU INVENTARIS", "Nomor seri kertas cocok dengan stok yang dikelola asisten perpustakaan."), ("CATATAN PEMINJAMAN", "Tara membuka lemari arsip pukul 16.12 sehari sebelum surat ditemukan."), ("TULISAN TANGAN", "Bentuk huruf pada label arsip yang ditulis Tara sama dengan tulisan di amplop.")], "Gabungkan akses, asal kertas, dan kecocokan tulisan.")
        ]
    },
    {
        "title": "REKAMAN PUKUL 00.13", "type": "KEJANGGALAN DIGITAL", "place": "Studio siaran sekolah", "time": "Rabu, 00.13 WIB",
        "brief": "Rekaman suara misterius muncul di komputer studio pada tengah malam. Isinya adalah pengumuman acara yang belum pernah disusun oleh panitia.",
        "report": "File audio berdurasi 13 detik muncul di folder siaran. Tidak ada jadwal rekaman malam itu. Komputer studio hanya bisa dibuka dengan akun operator.",
        "scene": "Adegan 1|Studio siaran kosong pada tengah malam.;Adegan 2|Komputer menyala dan akun operator aktif.;Adegan 3|File audio baru muncul di folder siaran.;Adegan 4|Log akses menunjukkan waktu 00.13.",
        "people": [("Mira Lestari", "Penyiar", "Memiliki naskah pengumuman acara."), ("Nando Prasetya", "Operator studio", "Mengelola komputer dan jadwal siaran."), ("Oki Firmansyah", "Teknisi audio", "Memeriksa mikrofon pada sore hari.")],
        "answer": "NANDO PRASETYA",
        "levels": [
            ("PEMULA", [("INFO FILE", "File dibuat pukul 00.13 dan tersimpan di folder khusus siaran."), ("JADWAL STUDIO", "Tidak ada jadwal penggunaan studio pada malam itu.")], "Siapa yang memiliki akses rutin ke komputer siaran?"),
            ("PENYELIDIK", [("RIWAYAT AKUN", "Akun operator aktif pada pukul 00.11."), ("CATATAN TEKNISI", "Oki menyelesaikan pemeriksaan mikrofon pukul 17.00."), ("DRAF NASKAH", "Mira menyimpan naskah di akun pribadinya, bukan folder siaran.")], "Bandingkan waktu file dibuat dengan aktivitas akun."),
            ("AHLI", [("LOG KOMPUTER", "File audio diekspor dari akun operator."), ("VERSI PROYEK", "Proyek audio sumber masih tersimpan pada komputer studio."), ("KARTU AKSES", "Pintu studio dibuka dengan kartu Nando pukul 00.08.")], "Log komputer dan kartu akses menunjukkan orang yang sama.")
        ]
    },
    {
        "title": "KODE DI LOKER 27", "type": "TEKA-TEKI", "place": "Koridor gedung timur", "time": "Kamis, 10.27 WIB",
        "brief": "Sebuah kode angka ditemukan di loker nomor 27. Kode itu mengarah pada kotak berisi foto lama yang seharusnya sudah hilang dari arsip sekolah.",
        "report": "Di balik label loker tertulis empat angka dan teka-teki singkat. Kotak foto ditemukan terkunci, sementara tiga siswa mengaku tidak mengetahui apa pun.",
        "scene": "Adegan 1|Koridor gedung timur terlihat lengang.;Adegan 2|Kode angka ditemukan di balik label loker 27.;Adegan 3|Petunjuk mengarah pada tanggal pendirian sekolah.;Adegan 4|Kotak foto lama ditemukan di ruang arsip.",
        "people": [("Farel Wijaya", "Ketua klub fotografi", "Mengarsipkan foto kegiatan sekolah."), ("Citra Ayuning", "Anggota klub sejarah", "Sedang meneliti dokumentasi sekolah."), ("Gilang Saputra", "Pengurus loker", "Mencatat pemakaian loker siswa.")],
        "answer": "CITRA AYUNING",
        "levels": [
            ("PEMULA", [("POTONGAN KERTAS", "Teka-teki menyebut tanggal ketika sekolah pertama kali berdiri."), ("FOTO LAMA", "Foto di dalam kotak memperlihatkan gedung sekolah sebelum direnovasi.")], "Siapa yang sedang meneliti sejarah sekolah?"),
            ("PENYELIDIK", [("ARSIP SEJARAH", "Buku sejarah yang dibaca Citra memuat tanggal pendirian sekolah."), ("CATATAN LOKER", "Loker 27 dibuka menggunakan kartu tamu perpustakaan."), ("DAFTAR FOTO", "Farel mencatat semua foto klub dan tidak menemukan foto tersebut.")], "Periksa siapa yang mencari tanggal dan punya akses ke arsip."),
            ("AHLI", [("KARTU TAMU", "Kartu tamu yang digunakan tercatat dipinjam Citra."), ("CATATAN PENELITIAN", "Citra menulis nomor loker 27 dalam buku penelitiannya."), ("KOTAK ARSIP", "Kotak foto dikembalikan dengan label klasifikasi sejarah yang dibuat Citra.")], "Nomor loker, kartu tamu, dan label arsip membentuk petunjuk yang konsisten.")
        ]
    },
    {
        "title": "HILANGNYA NASKAH PENTAS", "type": "KASUS PANGGUNG", "place": "Ruang teater", "time": "Sabtu, 14.40 WIB",
        "brief": "Naskah utama pertunjukan akhir tahun hilang tepat sebelum gladi bersih. Para pemain hanya memiliki salinan halaman pertama.",
        "report": "Naskah asli terakhir terlihat di meja sutradara. Tidak ada tanda ruangan dibobol. Seseorang diduga memindahkannya agar latihan tertunda.",
        "scene": "Adegan 1|Naskah berada di meja sutradara sebelum gladi.;Adegan 2|Ruang teater ditinggalkan sebentar.;Adegan 3|Naskah tidak ditemukan saat latihan dimulai.;Adegan 4|Salinan halaman pertama tertinggal di meja.",
        "people": [("Alya Kusuma", "Pemeran utama", "Meminta perubahan dialog sehari sebelumnya."), ("Reno Mahardika", "Penata panggung", "Memindahkan properti setelah latihan."), ("Vina Oktavia", "Asisten sutradara", "Menyimpan salinan dan jadwal latihan.")],
        "answer": "ALYA KUSUMA",
        "levels": [
            ("PEMULA", [("CORETAN DIALOG", "Ada catatan perubahan dialog dengan inisial A.K."), ("MEJA SUTRADARA", "Naskah terakhir terlihat setelah Alya meminta revisi.")], "Cocokkan inisial dan permintaan perubahan dialog."),
            ("PENYELIDIK", [("PESAN PRIBADI", "Alya menulis bahwa ia belum menyetujui akhir cerita."), ("JADWAL PROPERTI", "Reno memindahkan properti di panggung, bukan meja sutradara."), ("SALINAN VINA", "Salinan Vina masih lengkap sampai halaman terakhir.")], "Siapa yang memiliki alasan tidak menyetujui akhir cerita?"),
            ("AHLI", [("TAS KOSTUM", "Naskah asli ditemukan di dalam tas kostum karakter Alya."), ("CATATAN REVISI", "Tulisan pada catatan revisi cocok dengan catatan latihan Alya."), ("PENGAKUAN", "Alya mengaku menyimpan naskah karena ingin akhir cerita diubah.")], "Tempat penemuan naskah dan pengakuan menjadi bukti penentu.")
        ]
    }
]

CSS = r"""
@import url('https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@500;600;700;800&family=DM+Mono:wght@400;500&family=Manrope:wght@400;500;600;700;800&display=swap');
:root{--bg:#090e19;--surface:#111a2a;--surface2:#172338;--line:#2c3a50;--gold:#d8b66e;--red:#a84e55;--white:#f2f0e9;--muted:#9ba8ba}
*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;background:radial-gradient(ellipse at 78% -10%,#253653 0,transparent 38%),linear-gradient(135deg,#080d17,#0d1421 60%,#0a101b);color:var(--white);font-family:Manrope,Arial,sans-serif;line-height:1.65;min-height:100vh}
body:before{content:"";position:fixed;inset:0;pointer-events:none;opacity:.14;background-image:linear-gradient(#ffffff08 1px,transparent 1px),linear-gradient(90deg,#ffffff08 1px,transparent 1px);background-size:42px 42px}
header{position:sticky;top:0;z-index:10;border-bottom:1px solid #35445a;padding:16px max(5vw,22px);display:flex;align-items:center;justify-content:space-between;background:#090f1bd9;backdrop-filter:blur(16px)}
.brand{font:800 25px 'Barlow Condensed',sans-serif;letter-spacing:5px;color:var(--gold)}.brand small{display:block;font:9px 'DM Mono',monospace;letter-spacing:3px;color:var(--muted);margin-top:-4px}
.status,.eyebrow,.meta{font:10px 'DM Mono',monospace;letter-spacing:1.5px;color:var(--gold);text-transform:uppercase}
main{position:relative;max-width:1160px;margin:38px auto;padding:0 25px}
.hero{min-height:470px;padding:58px 7%;display:flex;flex-direction:column;justify-content:center;border:1px solid #46536a;background:linear-gradient(105deg,#101a2b 0%,#101a2bdf 48%,#101a2b55 100%),radial-gradient(circle at 85% 40%,#9c753a55,transparent 34%);position:relative;overflow:hidden;box-shadow:0 28px 70px #0007}
.hero:after{content:"CASE\A FILE";white-space:pre;position:absolute;right:5%;top:12%;font:800 clamp(80px,15vw,190px)/.78 'Barlow Condensed',sans-serif;letter-spacing:-5px;text-align:right;color:#d8b66e0b;pointer-events:none}
.hero:before{content:"";position:absolute;right:11%;top:16%;width:220px;height:290px;border:1px solid #d8b66e35;transform:rotate(8deg);box-shadow:0 0 0 12px #d8b66e08,0 0 0 24px #d8b66e06}
h1{font:800 clamp(52px,8vw,94px)/.88 'Barlow Condensed',sans-serif;letter-spacing:1px;margin:22px 0;color:#f4f0e6;text-transform:uppercase;position:relative;z-index:1}h1 em{font-style:normal;color:var(--gold)}
h2{font:700 clamp(30px,4vw,44px)/1.05 'Barlow Condensed',sans-serif;letter-spacing:.5px;text-transform:uppercase;margin:10px 0 14px}h3{font:700 19px 'Barlow Condensed',sans-serif;letter-spacing:1px;text-transform:uppercase;margin:8px 0;color:var(--gold)}
p{color:#c2ccda}.sub{max-width:630px;font-size:16px;position:relative;z-index:1}.rule{height:1px;background:linear-gradient(90deg,var(--gold),transparent);margin:26px 0}
.btn,button{display:inline-block;background:var(--gold);color:#111722;text-decoration:none;border:1px solid var(--gold);padding:13px 20px;font:700 11px 'DM Mono',monospace;letter-spacing:1px;cursor:pointer;margin:6px 7px 6px 0;transition:.2s}
.btn:hover,button:hover{background:#f0d18a;transform:translateY(-2px);box-shadow:0 8px 22px #d8b66e25}.btn.alt,button.alt{background:transparent;color:var(--white);border:1px solid #52627a}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(245px,1fr));gap:16px}
.card,.sheet{background:linear-gradient(145deg,#172338,#101927);border:1px solid #34445c;padding:23px;position:relative;box-shadow:0 14px 32px #0003;transition:.2s}
.card:hover{transform:translateY(-4px);border-color:#a88d58;box-shadow:0 20px 40px #0005}
.card:before{content:"";position:absolute;left:0;top:0;width:3px;height:48px;background:var(--gold)}
.card p{font-size:13px;min-height:62px}.card.locked{opacity:.35;filter:grayscale(.6)}
.tag{display:inline-block;color:var(--gold);font:10px 'DM Mono',monospace;border:1px solid #74603c;padding:4px 9px;letter-spacing:1px;background:#d8b66e0b}
.section-head{display:flex;justify-content:space-between;align-items:end;gap:20px;margin-bottom:22px}
.sheet{padding:30px;margin:18px 0;background:linear-gradient(145deg,#172338,#101927)}
.meta{color:var(--muted);margin:5px 0 18px}
.levels{display:grid;grid-template-columns:repeat(3,1fr);gap:14px}
.level{border:1px solid #46546a;padding:20px;background:linear-gradient(145deg,#1a2940,#111a29);position:relative;overflow:hidden}
.level:after{content:attr(data-level);position:absolute;right:8px;bottom:-28px;font:100px 'Barlow Condensed',sans-serif;color:#ffffff08}
.level b{display:block;font:700 27px 'Barlow Condensed',sans-serif;letter-spacing:1px;color:var(--gold);margin:8px 0}
.evidence{border:1px solid #34445b;border-left:3px solid var(--gold);background:#0c1523;padding:17px 20px;margin:13px 0;box-shadow:inset 0 0 25px #0002}
.evidence strong{font:10px 'DM Mono',monospace;color:var(--gold);letter-spacing:1px}
.person{padding:15px 0;border-bottom:1px solid var(--line)}.person b{color:var(--white);font-weight:700}.person span{color:var(--muted);font-size:12px}
label.choice{display:block;border:1px solid #3d4c63;padding:15px;margin:10px 0;background:#101a29;cursor:pointer;transition:.2s}
label.choice:hover{border-color:var(--gold);background:#19263a}input{accent-color:var(--gold);margin-right:10px}
.notice{border:1px solid #806b43;background:#272719;padding:16px 19px;color:#e0d2ae}
footer{position:relative;text-align:center;padding:38px;color:#748197;font:10px 'DM Mono',monospace;letter-spacing:1px;border-top:1px solid #263449;margin-top:50px}
@media(max-width:650px){header{padding:14px 18px}.status{display:none}main{margin:24px auto;padding:0 15px}.hero{padding:38px 24px;min-height:390px}.levels{grid-template-columns:1fr}.section-head{display:block}.hero:before{right:-80px;opacity:.5}}
/* Tampilan membuka berkas investigasi: folder, lembaran, sticky notes, dan foto */
.case-room{padding:28px 0 45px}.file-cover{position:relative;max-width:900px;margin:22px auto 42px;padding:34px 38px;background:linear-gradient(135deg,#e0cca4,#b99b69);color:#252019;transform:rotate(-1deg);box-shadow:0 22px 55px #0009;border:1px solid #f0dfb7}.file-cover:before{content:"";position:absolute;inset:10px;border:1px dashed #5f4b2d77;pointer-events:none}.file-cover .tag{color:#49371f;border-color:#765a32;background:#fff5d8aa}.file-cover h2{font:800 clamp(34px,6vw,58px)/.98 'Barlow Condensed',sans-serif;letter-spacing:1px;margin:18px 0 10px;color:#211b14}.file-cover .meta{color:#51432e;font:11px 'DM Mono',monospace;letter-spacing:1px}.stamp{position:absolute;right:35px;top:34px;border:3px double #8a3737;color:#8a3737;padding:7px 12px;font:700 12px 'DM Mono',monospace;transform:rotate(10deg);letter-spacing:2px}.case-paper-grid{display:grid;grid-template-columns:1.2fr .8fr;gap:28px;align-items:start;max-width:980px;margin:auto}.paper-stack{position:relative;background:#e8dfc9;color:#29251e;padding:27px 28px;margin:8px 0 28px;box-shadow:0 15px 35px #0008;transform:rotate(-1deg);border:1px solid #fff8e7}.paper-stack:before{content:"";position:absolute;inset:6px;border:1px solid #c4b89c;pointer-events:none}.paper-stack h3{color:#282219;font:800 25px 'Barlow Condensed',sans-serif;letter-spacing:1px;margin:4px 0 12px}.paper-stack p{color:#494236;font-size:13px;line-height:1.8}.paper-label{font:10px 'DM Mono',monospace;color:#8b3939;letter-spacing:1.5px;border-bottom:1px solid #b7aa8e;padding-bottom:9px;margin-bottom:14px}.paper-note{background:#e7d38c;color:#3a321f;padding:18px 19px;box-shadow:0 12px 25px #0007;transform:rotate(2deg);margin:24px 8px;font-size:13px;position:relative}.paper-note:before{content:"";position:absolute;top:-8px;left:45%;width:48px;height:15px;background:#eee4c5aa;transform:rotate(-3deg)}.photo-card{background:#eee8d8;padding:10px 10px 35px;color:#30291e;box-shadow:0 14px 30px #0008;transform:rotate(3deg);margin:18px 12px}.photo-placeholder{height:150px;background:linear-gradient(145deg,#333b43,#777568 55%,#252a30);display:flex;align-items:center;justify-content:center;color:#d8cba9;font:700 15px 'DM Mono',monospace;letter-spacing:2px;text-align:center}.photo-card small{display:block;color:#514838;text-align:center;margin-top:10px;font:11px 'DM Mono',monospace}.suspect-paper{background:#ded4bd;color:#30291f;padding:14px 16px;margin:12px 0;box-shadow:0 8px 20px #0005;border-left:4px solid #8d3d3d;transform:rotate(-.5deg)}.suspect-paper b{color:#30291f;font:700 18px 'Barlow Condensed',sans-serif}.suspect-paper span{color:#79684c;font-size:11px}.suspect-paper p{color:#4d4435;font-size:12px;margin:5px 0 0}.level-folder{max-width:980px;margin:35px auto 0;padding:25px;border:1px solid #8d744d;background:linear-gradient(145deg,#172338,#0e1725);box-shadow:0 18px 35px #0005}.level-folder h3{font:800 30px 'Barlow Condensed',sans-serif;color:var(--gold);margin:0 0 5px}@media(max-width:700px){.case-paper-grid{grid-template-columns:1fr}.file-cover{padding:28px 24px;margin:18px 6px 35px}.stamp{right:22px;top:22px;font-size:9px}.photo-card{max-width:260px;margin:20px auto}.level-folder{padding:18px 14px}}


/* CASEFILE 2D STORY CUTSCENE */
.story-stage{height:360px;min-height:360px;background:linear-gradient(#303d49 0 62%,#665846 62% 100%);overflow:hidden;isolation:isolate}
.scene-backdrop{position:absolute;inset:0;overflow:hidden;background:linear-gradient(180deg,#293744 0 68%,#655642 68%)}
.scene-window{position:absolute;left:8%;top:9%;width:25%;height:42%;border:9px solid #6d6253;background:linear-gradient(135deg,#8b9aa0,#d4b98b);box-shadow:0 0 0 2px #1d2730}
.scene-furniture{position:absolute;right:12%;bottom:20%;width:31%;height:23%;background:#59402f;border:8px solid #876b4e;box-shadow:0 12px 0 #34291f}
.scene-prop{position:absolute;right:23%;bottom:43%;font-size:54px;color:#e6c987;text-shadow:0 4px 10px #111;z-index:2;transition:.6s}
.scene-actors{position:absolute;inset:0;z-index:3}
.story-actor{position:absolute;bottom:17%;width:82px;height:190px;transform:translateX(-50%);transition:left 1.4s cubic-bezier(.2,.8,.2,1),transform .6s;filter:drop-shadow(0 8px 5px #1118)}
.actor-1{left:18%}.actor-2{left:50%}.actor-3{left:82%}
.actor-shadow{position:absolute;bottom:-4px;left:5px;width:72px;height:13px;border-radius:50%;background:#1118}
.actor-head{position:absolute;top:0;left:23px;width:38px;height:47px;border-radius:46% 46% 43% 43%;background:linear-gradient(90deg,#a96e50,#d69b77);z-index:2;box-shadow:inset -5px 0 #88553f}
.actor-hair{position:absolute;left:-2px;top:-5px;width:42px;height:23px;border-radius:55% 55% 20% 20%;background:var(--hair)}
.actor-eye{position:absolute;top:22px;left:11px;width:4px;height:3px;border-radius:50%;background:#241b18}.actor-eye.second{left:24px}
.actor-body{position:absolute;top:43px;left:12px;width:61px;height:83px;border-radius:18px 18px 8px 8px;background:linear-gradient(90deg,var(--coat),color-mix(in srgb,var(--coat),white 18%));z-index:1}
.actor-arm{position:absolute;top:9px;width:15px;height:68px;border-radius:12px;background:var(--coat);transform-origin:top;transition:transform .5s}
.actor-arm.left{left:-9px;transform:rotate(9deg)}.actor-arm.right{right:-9px;transform:rotate(-9deg)}
.actor-leg{position:absolute;top:119px;width:20px;height:58px;border-radius:5px 5px 9px 9px;background:#292d34;transform-origin:top;transition:transform .35s}
.actor-leg.left{left:23px}.actor-leg.right{left:43px}
.actor-name{position:absolute;top:184px;left:50%;transform:translateX(-50%);white-space:nowrap;font-size:10px;color:#f3e5c9;background:#111d;padding:3px 7px;border-radius:3px}
.story-actor.walking .actor-leg.left{animation:walkLeg .35s infinite alternate}.story-actor.walking .actor-leg.right{animation:walkLeg .35s infinite alternate-reverse}
.story-actor.reaching .actor-arm.right{transform:rotate(-75deg)}
.scene-clue{position:absolute;z-index:4;right:25%;bottom:44%;font-size:35px;color:#ffe49a;opacity:0;transform:translateY(-100px) scale(.5);text-shadow:0 0 20px #ffd36b;transition:1s}
.scene-clue.found{opacity:1;transform:translateY(0) scale(1);animation:cluePulse 1.2s infinite}
.scene-caption{z-index:6}
@keyframes walkLeg{to{transform:rotate(28deg)}}@keyframes cluePulse{50%{filter:brightness(1.8);scale:1.2}}
.story-stage[data-case="1"] .scene-window{background:linear-gradient(135deg,#9c8b71,#e1c58e)}
.story-stage[data-case="2"] .scene-backdrop{background:linear-gradient(#273b4c 0 68%,#57483d 68%)}
.story-stage[data-case="3"] .scene-backdrop{background:linear-gradient(#101b2c 0 68%,#34323a 68%)}
.story-stage[data-case="4"] .scene-backdrop{background:linear-gradient(#35434a 0 68%,#625c4e 68%)}
.story-stage[data-case="4"] .scene-prop{content:"▤"}
@media(max-width:600px){.story-stage{height:300px;min-height:300px}.story-actor{scale:.78;transform-origin:bottom center}.scene-caption{font-size:11px}}

/* REKONSTRUKSI ADEGAN + DOSSIER TERSANGKA */
.simulator{max-width:980px;margin:28px auto;padding:22px;background:linear-gradient(145deg,#101a29,#1c2632);border:1px solid #786344;box-shadow:0 20px 50px #0008}
.sim-stage{min-height:230px;position:relative;overflow:hidden;border:1px solid #796344;background:radial-gradient(ellipse at 50% 90%,#66513b 0,#292b2b 42%,#111925 100%);display:flex;align-items:center;justify-content:center;text-align:center;padding:25px}
.sim-stage:before{content:"";position:absolute;inset:0;background:repeating-linear-gradient(90deg,transparent 0 80px,#d5bd8a0a 81px 83px);animation:scenePan 12s linear infinite}
.scene-object{position:relative;z-index:1;font:700 clamp(22px,4vw,38px) 'Barlow Condensed',sans-serif;color:#e8d8b7;text-shadow:0 4px 18px #000;animation:objectEnter .8s both}
.scene-caption{position:absolute;z-index:2;bottom:12px;left:12px;right:12px;background:#080d14d9;color:#eadfc9;padding:10px;font-size:13px;letter-spacing:.3px}
.scene-progress{height:4px;background:#45413a;margin:14px 0}.scene-progress span{display:block;height:100%;width:0;background:#bd9a5d;transition:width .4s}
.scene-controls{display:flex;gap:10px;flex-wrap:wrap;align-items:center}.scene-controls button{margin:0}.suspect-gallery{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px;margin:16px 0 28px}
.suspect-visual{background:linear-gradient(160deg,#e5d8bc,#bca987);padding:12px;color:#29241c;box-shadow:0 12px 25px #0006;transform:rotate(var(--tilt));transition:transform .3s,box-shadow .3s;cursor:pointer}
.suspect-visual:hover{transform:translateY(-8px) rotate(0) scale(1.02);box-shadow:0 20px 35px #0009}
.suspect-avatar{height:125px;display:flex;align-items:center;justify-content:center;position:relative;overflow:hidden;background:linear-gradient(145deg,var(--avatar),#242833);color:#f0dfbd;font:800 44px 'Barlow Condensed',sans-serif;letter-spacing:2px}
.suspect-avatar:before{content:"";position:absolute;width:76px;height:76px;border-radius:50% 50% 42% 42%;background:#151922;top:22px;opacity:.72;box-shadow:0 70px 0 18px #151922}
.suspect-avatar span{position:relative;z-index:1;text-shadow:0 2px 8px #000}
.suspect-visual b{display:block;font:700 19px 'Barlow Condensed',sans-serif;margin-top:10px}.suspect-visual small{font:10px 'DM Mono',monospace;color:#6f5737}
@keyframes scenePan{from{transform:translateX(-20px)}to{transform:translateX(20px)}}@keyframes objectEnter{from{opacity:0;transform:translateY(-45px) scale(.92)}to{opacity:1;transform:translateY(0) scale(1)}}


/* LOKASI BERBEDA UNTUK SETIAP REKONSTRUKSI */
.scene-case-0 .scene-backdrop{background:linear-gradient(180deg,#263542 0 54%,#594735 55% 100%)}
.scene-case-0 .scene-window{background:linear-gradient(135deg,#879da0,#344d60)}
.scene-case-0 .scene-furniture{background:linear-gradient(#8a6946,#4d3727);width:45%;left:28%}
.scene-case-1 .scene-backdrop{background:linear-gradient(180deg,#263c4a 0 55%,#5b4937 56% 100%)}
.scene-case-1 .scene-window{left:auto;right:9%;background:linear-gradient(135deg,#d4c6a2,#526778)}
.scene-case-1 .scene-furniture{left:34%;width:34%;height:25%;bottom:17%;background:linear-gradient(#795b3f,#352a22)}
.scene-case-2 .scene-backdrop{background:linear-gradient(180deg,#101923 0 55%,#272b30 56% 100%)}
.scene-case-2 .scene-window{background:linear-gradient(135deg,#111b29,#26384b);border-color:#111}
.scene-case-2 .scene-furniture{left:24%;width:52%;height:14%;background:linear-gradient(#48515a,#202832);border-color:#68717a}
.scene-case-3 .scene-backdrop{background:linear-gradient(180deg,#35404a 0 55%,#51483a 56% 100%)}
.scene-case-3 .scene-window{left:38%;width:24%;background:linear-gradient(135deg,#75858c,#303d48)}
.scene-case-3 .scene-furniture{left:36%;width:28%;height:24%;background:linear-gradient(#6d6555,#353128)}
.scene-case-4 .scene-backdrop{background:linear-gradient(180deg,#3c3030 0 55%,#4b392e 56% 100%)}
.scene-case-4 .scene-window{background:linear-gradient(135deg,#9b7860,#42323a)}
.scene-case-4 .scene-furniture{left:25%;width:50%;height:16%;background:linear-gradient(#806043,#3d2b20)}
.scene-clue{cursor:pointer}
.scene-controls button{min-height:42px}

/* CASEFILE 2D CINEMATIC POLISH */
.story-stage{height:430px;min-height:430px;background:linear-gradient(180deg,#18212b 0%,#35404a 56%,#211d1a 57%,#30251d 100%);isolation:isolate}
.story-stage:after{content:"";position:absolute;inset:0;pointer-events:none;z-index:1;background:linear-gradient(90deg,#080b1277,transparent 18%,transparent 82%,#080b1277),linear-gradient(0deg,#080b1266,transparent 45%); }
.scene-backdrop{position:absolute;inset:0;z-index:0;overflow:hidden;background:radial-gradient(ellipse at 50% 42%,#c1a77a20,transparent 52%)}
.scene-window{position:absolute;top:8%;left:8%;width:23%;height:47%;border:9px solid #302b27;background:linear-gradient(135deg,#8da0a2,#35495b 48%,#1d2936);box-shadow:inset 0 0 0 3px #b69a6a,0 12px 25px #0007}
.scene-window:before,.scene-window:after{content:"";position:absolute;background:#302b27}
.scene-window:before{width:7px;height:100%;left:50%}.scene-window:after{height:7px;width:100%;top:50%}
.scene-furniture{position:absolute;bottom:17%;left:29%;width:43%;height:18%;background:linear-gradient(#75583e,#3e2e24);border:5px solid #9a7950;box-shadow:0 16px 0 -5px #171411}
.scene-furniture:before,.scene-furniture:after{content:"";position:absolute;top:100%;width:12px;height:48px;background:#35271f}
.scene-furniture:before{left:10%}.scene-furniture:after{right:10%}
.scene-prop{right:44%;bottom:34%;font-size:clamp(34px,6vw,62px);filter:drop-shadow(0 8px 5px #0009);animation:propPulse 3s ease-in-out infinite}
.story-actor{width:92px;height:224px;bottom:13%;z-index:3}
.actor-head{left:25px;width:43px;height:51px;border-radius:46% 46% 44% 44%;background:linear-gradient(90deg,#89583f,#dca17d 48%,#b87959);box-shadow:inset -6px -1px #89583f,0 2px 4px #1118}
.actor-hair{left:-3px;top:-7px;width:49px;height:27px;border-radius:60% 55% 20% 20%;background:var(--hair);box-shadow:inset 0 -5px #0003}
.actor-head:after{content:"";position:absolute;bottom:-5px;left:14px;width:16px;height:11px;background:#bd8568;border-radius:0 0 7px 7px}
.actor-eye{top:23px;left:12px;width:5px;height:4px;background:#201715;box-shadow:0 0 0 1px #f0d4bb55}
.actor-eye.second{left:27px}
.actor-nose{position:absolute;top:25px;left:21px;width:5px;height:9px;border-right:1px solid #754934;border-bottom:1px solid #754934;transform:rotate(12deg)}
.actor-mouth{position:absolute;top:37px;left:19px;width:9px;height:3px;border-bottom:1px solid #633d35;border-radius:50%}
.actor-body{top:47px;left:12px;width:68px;height:91px;border-radius:17px 17px 9px 9px;background:linear-gradient(90deg,color-mix(in srgb,var(--coat),black 20%),var(--coat) 48%,color-mix(in srgb,var(--coat),white 17%));box-shadow:inset 0 -8px #0002}
.actor-collar{position:absolute;top:0;left:24px;width:19px;height:18px;background:#e0d3bb;clip-path:polygon(0 0,100% 0,50% 100%)}
.actor-badge{position:absolute;top:27px;right:9px;width:8px;height:11px;background:#c8aa70;border:1px solid #f0d9a0}
.actor-arm{width:16px;height:72px;background:linear-gradient(90deg,#9b684d,#d09370);border:2px solid color-mix(in srgb,var(--coat),black 25%)}
.actor-arm.left{left:-10px;top:8px}.actor-arm.right{right:-10px;top:8px}
.actor-leg{top:133px;width:22px;height:78px;border-radius:8px 8px 5px 5px;background:linear-gradient(90deg,#20242a,#41434a);transform-origin:top}
.actor-leg.left{left:23px}.actor-leg.right{left:49px}
.actor-leg:after{content:"";position:absolute;bottom:-3px;left:-3px;width:28px;height:12px;border-radius:8px 12px 4px 4px;background:#17191d}
.actor-name{position:absolute;top:230px;left:50%;transform:translateX(-50%);white-space:nowrap;color:#f1dfbd;background:#101722d9;padding:4px 8px;border:1px solid #8d744e;font:10px 'DM Mono',monospace;letter-spacing:.6px}
.story-actor.walking .actor-leg.left{animation:legWalk .32s infinite alternate}
.story-actor.walking .actor-leg.right{animation:legWalk .32s infinite alternate-reverse}
.story-actor.walking .actor-arm.left{animation:armWalk .32s infinite alternate}
.story-actor.walking .actor-arm.right{animation:armWalk .32s infinite alternate-reverse}
.story-actor.reaching .actor-arm.right{transform:rotate(-78deg);height:80px}
.story-actor.reaching{transform:translateX(-50%) rotate(-3deg)}
.story-actor.suspect-focus{filter:drop-shadow(0 0 12px #eacb83);z-index:5}
.scene-clue{z-index:4;width:52px;height:52px;display:grid;place-items:center;border-radius:50%;background:#d7b56c;color:#352515;border:3px solid #f3dfad;box-shadow:0 0 0 0 #e6c98799;right:28%;bottom:37%;font-size:27px;opacity:0;transform:scale(.2);transition:.55s}
.scene-clue.found{opacity:1;transform:scale(1);animation:clueFound 1.3s infinite}
.suspect-avatar{height:155px;background:linear-gradient(145deg,#293b48,#111b27);position:relative}
.suspect-avatar:before{content:"";position:absolute;bottom:0;left:50%;transform:translateX(-50%);width:76px;height:78px;border-radius:35px 35px 0 0;background:linear-gradient(90deg,var(--avatar),#c5b08b,var(--avatar))}
.suspect-avatar:after{content:"";position:absolute;left:50%;top:24px;transform:translateX(-50%);width:49px;height:61px;border-radius:45% 45% 42% 42%;background:linear-gradient(90deg,#9b674d,#d8a17b 55%,#9b674d);box-shadow:inset 0 10px var(--hair,#29221f)}
.suspect-avatar span{position:absolute;z-index:2;bottom:7px;left:50%;transform:translateX(-50%);font:9px 'DM Mono',monospace;color:#fff;background:#101722c9;padding:3px 6px}
@keyframes legWalk{from{transform:rotate(-22deg)}to{transform:rotate(22deg)}}
@keyframes armWalk{from{transform:rotate(22deg)}to{transform:rotate(-22deg)}}
@keyframes clueFound{0%,100%{box-shadow:0 0 0 0 #e6c98766}50%{box-shadow:0 0 0 17px #e6c98700}}
@keyframes propPulse{0%,100%{transform:translateY(0)}50%{transform:translateY(-5px)}}
@media(max-width:650px){.story-stage{height:330px;min-height:330px}.story-actor{transform:translateX(-50%) scale(.78);transform-origin:bottom center}.story-actor.walking{transform:translateX(-50%) scale(.78)}.scene-window{height:38%}.scene-furniture{bottom:19%}}

@media(max-width:650px){.suspect-gallery{grid-template-columns:1fr 1fr}.simulator{padding:13px}.sim-stage{min-height:190px}}

/* ANIMASI SINEMATIK CASEFILE */
@keyframes dossierIn{0%{opacity:0;transform:translateY(32px) scale(.97);filter:blur(4px)}100%{opacity:1;transform:translateY(0) scale(1);filter:blur(0)}}
@keyframes paperDrop{0%{opacity:0;transform:translateY(-42px) rotate(-6deg)}70%{opacity:1;transform:translateY(4px) rotate(1deg)}100%{opacity:1;transform:translateY(0) rotate(0)}}
@keyframes stampIn{0%{opacity:0;scale:2.2;rotate:-25deg}100%{opacity:1;scale:1;rotate:10deg}}
@keyframes noteFloat{0%,100%{translate:0 0}50%{translate:0 -6px}}
@keyframes scan{0%{transform:translateY(-120%);opacity:0}15%{opacity:.4}90%{opacity:.15}100%{transform:translateY(900%);opacity:0}}
@keyframes shine{0%,65%{transform:translateX(-140%)}100%{transform:translateX(140%)}}
body{overflow-x:hidden}
body:after{content:"";position:fixed;z-index:30;pointer-events:none;left:0;right:0;top:-15%;height:12%;background:linear-gradient(180deg,transparent,#d8b66e18,transparent);animation:scan 9s linear infinite}
.hero,.section-head,.sheet{animation:dossierIn .8s cubic-bezier(.2,.8,.2,1) both}
.file-cover{animation:paperDrop .85s cubic-bezier(.18,.8,.25,1) both;transform-origin:50% 0}
.stamp{animation:stampIn .65s .4s both}
.paper-stack,.photo-card{animation:paperDrop .8s .25s both}
.paper-note{animation:noteFloat 5s ease-in-out infinite}
.level-folder{animation:dossierIn .8s .4s both}
.card{animation:dossierIn .65s both;animation-delay:calc(var(--i,0)*90ms)}
.suspect-paper,.evidence{animation:paperDrop .6s both;animation-delay:calc(var(--i,0)*100ms)}
.evidence{position:relative;overflow:hidden;cursor:pointer;transition:transform .35s,border-color .35s,box-shadow .35s;transform-origin:left center}
.evidence:nth-of-type(odd){animation:paperDrop .65s both, clueFloat 6s ease-in-out 1s infinite}
.evidence:nth-of-type(even){animation:paperDrop .65s both, clueFloat 7s ease-in-out 1.4s infinite reverse}
.evidence:before{content:"";position:absolute;top:-120%;left:0;width:100%;height:65%;pointer-events:none;background:linear-gradient(180deg,transparent,#d8b66e22,transparent);transition:none}
.evidence:hover{transform:translateX(9px) scale(1.012);border-color:var(--gold);box-shadow:0 12px 30px #0006,0 0 18px #d8b66e18}
.evidence:hover:before{animation:clueScan 1.2s ease}
.evidence:after{content:"KLIK UNTUK PERIKSA";position:absolute;right:12px;top:12px;color:#9ba8ba;font:9px 'DM Mono',monospace;letter-spacing:1px;opacity:.65;transition:.25s}
.evidence.inspected{border-color:#b99a5a;background:linear-gradient(110deg,#182638,#253047);box-shadow:inset 0 0 24px #d8b66e12,0 0 18px #d8b66e15}
.evidence.inspected:after{content:"✓ SUDAH DIPERIKSA";color:#e4c77f;opacity:1}
.evidence.inspected strong:before{content:"◉ ";color:#e4c77f}
@keyframes clueFloat{0%,100%{translate:0 0}50%{translate:0 -3px}}
@keyframes clueScan{0%{top:-120%;opacity:0}20%{opacity:1}100%{top:150%;opacity:0}}
.file-cover:after{content:"";position:absolute;inset:0;pointer-events:none;background:linear-gradient(110deg,transparent 35%,#fff5 50%,transparent 65%);transform:translateX(-140%);animation:shine 6s 1.4s infinite}
.btn,button{position:relative;overflow:hidden;transition:transform .22s,box-shadow .22s,background .22s}
.btn:hover,button:hover{transform:translateY(-3px);box-shadow:0 12px 26px #d8b66e30}
.reveal{opacity:0;transform:translateY(16px);transition:opacity .6s ease,transform .6s ease}
.reveal.visible{opacity:1;transform:translateY(0)}
@media(prefers-reduced-motion:reduce){*,*:before,*:after{animation:none!important;transition:none!important;scroll-behavior:auto!important}}
@media(max-width:700px){.file-cover{animation-duration:.55s}.paper-stack{padding:22px 19px}.paper-note{margin:18px 4px}.case-paper-grid{gap:12px}}


"""

CSS += r"""
/* VISUAL REFRESH: lebih cerah, hidup, dan interaktif */
:root{--bg:#14243a;--surface:#f7f0df;--surface2:#e8f3f5;--line:#b7cbd0;--gold:#ffd166;--red:#e76f70;--white:#fffaf0;--muted:#b9d0dc}
body{background:radial-gradient(ellipse at 12% 5%,#397f91 0,transparent 34%),radial-gradient(ellipse at 90% 20%,#6d5a91 0,transparent 30%),linear-gradient(135deg,#132b46,#1c4560 55%,#273a62);}
header{background:#142b43eF;border-bottom:1px solid #7ab4bd}
.brand{color:#ffe08a;text-shadow:0 0 18px #ffd16655}
.hero{background:linear-gradient(110deg,#24516bF2 0%,#28657bE8 55%,#4e6889b8 100%);border:1px solid #9ed9d5;box-shadow:0 25px 65px #071b2d77;animation:hero-arrive .9s both}
.hero:after{color:#fff2}
h1 em{color:#ffe08a}
.card,.sheet,.level-folder{background:linear-gradient(145deg,#f8f2e5,#deedf0);color:#243447;border:1px solid #b4d0d0;box-shadow:0 15px 35px #071b2d44}
.card p,.sheet p,.level-folder p{color:#43566a}
.card h3,.sheet h3,.level-folder h3{color:#1c6172}
.meta{color:#547487}
.eyebrow{color:#ffe08a}
.btn,button{background:#ffe08a;border-color:#ffe08a;color:#26384a;border-radius:7px;box-shadow:0 5px 0 #c69e48;transition:transform .22s,box-shadow .22s}
.btn:hover,button:hover{transform:translateY(-3px) scale(1.025);box-shadow:0 8px 0 #c69e48}
.btn.alt,button.alt{background:#fff8e8;color:#31536a;border-color:#8cb8c1}
.file-cover{background:linear-gradient(135deg,#fff3c9,#e7c98c);border-radius:5px}
.evidence{background:#fff9e9;color:#26384a;border-color:#b8d2d3;border-left-color:#e6a94c;border-radius:8px;animation:fade-up .55s both;animation-delay:calc(var(--i,0)*.08s)}
.evidence p{color:#43566a}
.notice{background:#d9f0e9;color:#244d4d;border:1px solid #83c4b7;border-radius:8px}
label.choice{background:#f8f3e8;color:#294052;border-color:#b5cbd0;border-radius:8px}
label.choice .meta{color:#547487}
.grid .card{animation:fade-up .65s both;animation-delay:calc(var(--i,0)*.09s)}
.simulator{background:linear-gradient(135deg,#e7f4f1,#d6e9f0);color:#254256;border:1px solid #a6d0d0;border-radius:15px;padding:24px;box-shadow:0 16px 35px #081e3344;margin:30px 0}
.simulator .eyebrow{color:#267487}.simulator h3{color:#1b6072!important}
.story-stage{border:4px solid #f9e5b4;border-radius:12px;box-shadow:0 14px 30px #17394c44}
.scene-caption{background:#102d43dd;color:#fff8e8;border-radius:0 0 8px 8px}
.scene-controls{display:flex;flex-wrap:wrap;gap:8px}
.suspect-visual{transition:transform .25s,box-shadow .25s;cursor:pointer}.suspect-visual:hover{transform:translateY(-7px) rotate(0)!important;box-shadow:0 18px 30px #061a2d55}
.paper-stack{border-radius:4px}
@keyframes hero-arrive{from{opacity:0;transform:translateY(22px)}to{opacity:1;transform:translateY(0)}}
@keyframes fade-up{from{opacity:0;transform:translateY(16px)}to{opacity:1;transform:translateY(0)}}
@media(max-width:650px){.simulator{padding:14px}.scene-controls button{width:100%}}
/* aksi menulis: lengan bergerak dan catatan muncul bertahap */
.story-actor.writing .actor-arm.right{animation:write-arm .38s ease-in-out infinite alternate;transform-origin:top center}
.story-actor.writing .actor-arm.left{animation:steady-arm .7s ease-in-out infinite alternate;transform-origin:top center}
@keyframes write-arm{from{transform:rotate(-28deg)}to{transform:rotate(8deg)}}
@keyframes steady-arm{from{transform:rotate(22deg)}to{transform:rotate(8deg)}}
.scene-message{position:absolute;z-index:5;left:48%;top:18%;transform:translateX(-50%) rotate(-3deg);width:min(230px,48%);padding:14px;background:#fff6d9;color:#26384a;border:2px solid #d8b66e;box-shadow:0 10px 24px #071b2d66;font:600 12px Manrope,sans-serif;opacity:0;transition:.45s}
.scene-message.visible{opacity:1;animation:note-pop .5s both}
@keyframes note-pop{from{transform:translateX(-50%) translateY(18px) rotate(-8deg) scale(.8)}to{transform:translateX(-50%) rotate(-3deg) scale(1)}}
"""
HTML = r"""<!doctype html><html lang="id"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>CASEFILE — Biro Investigasi</title><style>""" + CSS + r"""</style></head><body>
<header><div class="brand">CASEFILE<small>BIRO INVESTIGASI SEKOLAH</small></div><div class="status">● SISTEM AKTIF / ARSIP RAHASIA</div></header><main>
{% if page=='home' %}
<section class="hero"><div class="eyebrow">ARSIP KHUSUS · DIVISI PENYELIDIKAN</div><h1>Setiap petunjuk<br>menyimpan <em>cerita.</em></h1><p class="sub">Lima perkara belum terpecahkan. Baca laporan, periksa bukti, dengarkan keterangan, lalu susun kesimpulanmu sendiri.</p><div><a class="btn" href="{{url_for('arsip')}}">BUKA ARSIP PERKARA →</a></div><div class="meta" style="margin-top:28px">ARSIP TERSEDIA: 05 / TINGKAT: 03 / {{selesai}} PERKARA SELESAI</div></section><div class="rule"></div>
<div class="grid"><div class="card"><div class="meta">01 / METODE</div><h3>Amati detail</h3><p>Jangan terburu-buru menuduh. Setiap bukti punya konteks dan waktu.</p></div><div class="card"><div class="meta">02 / ANALISIS</div><h3>Rangkai fakta</h3><p>Bandingkan keterangan para tokoh dan temukan bagian yang tidak cocok.</p></div><div class="card"><div class="meta">03 / KESIMPULAN</div><h3>Ungkap perkara</h3><p>Pilih kesimpulan berdasarkan bukti yang tersedia.</p></div></div>
{% elif page=='arsip' %}
<div class="section-head"><div><div class="eyebrow">RUANG ARSIP / 01</div><h2>Daftar Perkara</h2><p class="sub">Pilih berkas yang ingin kamu selidiki. Perkara berikutnya terbuka setelah perkara sebelumnya selesai.</p></div><div class="meta">{{selesai}} / 5 SELESAI</div></div>
<div class="grid">{% for k in kasus %}<article class="card {% if loop.index0>selesai %}locked{% endif %}"><div class="meta">BERKAS 0{{loop.index}} · {{k.type}}</div><h3>{{k.title}}</h3><p>{{k.brief}}</p>{% if loop.index0<=selesai %}<a class="btn" href="{{url_for('detail',kid=loop.index0)}}">BUKA BERKAS →</a>{% else %}<span class="meta">TERKUNCI · SELESAIKAN BERKAS SEBELUMNYA</span>{% endif %}</article>{% endfor %}</div>
{% elif page=='detail' %}
<section class="case-room"><div class="eyebrow">RUANG PENYELIDIKAN / BERKAS 0{{kid+1}} / AKSES TERBUKA</div>
<div class="file-cover"><div class="stamp">RAHASIA</div><div class="paper-label">CASEFILE · DOKUMEN PENYELIDIKAN RESMI</div><span class="tag">{{kasus.type}}</span><h2>{{kasus.title}}</h2><div class="meta">LOKASI: {{kasus.place}} &nbsp; / &nbsp; WAKTU: {{kasus.time}}</div><p style="color:#3c3222;max-width:650px;font-size:14px">{{kasus.brief}}</p><div class="meta">STATUS BERKAS: AKTIF · PRIORITAS: TINGGI</div></div>
<section class="simulator"><div class="eyebrow">REKONSTRUKSI KEJADIAN / SIMULASI VISUAL</div><h3 id="scene-title" style="color:var(--gold)">Adegan 1</h3><div class="sim-stage story-stage" data-case="{{kid}}">
<div class="scene-backdrop"><div class="scene-window"></div><div class="scene-furniture"></div><div class="scene-prop" id="scene-prop">▣</div></div>
<div class="scene-actors">{% for t in kasus.people %}<div class="story-actor actor-{{loop.index}}" data-actor="{{loop.index0}}" style="--coat:{% if loop.index==1 %}#455a68{% elif loop.index==2 %}#80534a{% else %}#53664f{% endif %};--hair:{% if loop.index==1 %}#29221f{% elif loop.index==2 %}#17191c{% else %}#4b3024{% endif %}"><div class="actor-shadow"></div><div class="actor-head"><i class="actor-hair"></i><i class="actor-eye"></i><i class="actor-eye second"></i><i class="actor-nose"></i><i class="actor-mouth"></i></div><div class="actor-body"><i class="actor-collar"></i><i class="actor-badge"></i><i class="actor-arm left"></i><i class="actor-arm right"></i></div><div class="actor-leg left"></div><div class="actor-leg right"></div><span class="actor-name">{{t[0]}}</span></div>{% endfor %}</div>
<div class="scene-clue" id="scene-clue">✦</div><div class="scene-caption" id="scene-caption">Tekan PUTAR SIMULASI untuk melihat kejadian.</div></div><div class="scene-progress"><span id="scene-progress"></span></div><div class="scene-controls"><button type="button" id="scene-play">▶ PUTAR SIMULASI</button><button type="button" class="btn alt" id="scene-next">ADEGAN BERIKUTNYA →</button><button type="button" class="btn alt" id="scene-reset">↺ ULANGI</button></div></section>
<h3 style="color:var(--gold);margin-top:30px">IDENTITAS PARA TERSANGKA</h3><p class="sub">Pilih kartu untuk membaca profil dan keterangan masing-masing.</p><div class="suspect-gallery">{% for t in kasus.people %}<article class="suspect-visual" style="--tilt:{% if loop.index==2 %}1deg{% else %}-1deg{% endif %};--avatar:{% if loop.index==1 %}#53616a{% elif loop.index==2 %}#76514a{% else %}#4b5b4d{% endif %}" tabindex="0"><div class="suspect-avatar"><span>{{t[0].split()[0][0]}}{{t[0].split()[-1][0]}}</span></div><b>{{t[0]}}</b><small>{{t[1]}}</small><p>{{t[2]}}</p></article>{% endfor %}</div>
<div class="case-paper-grid"><div><article class="paper-stack"><div class="paper-label">DOKUMEN 01 / LAPORAN KEJADIAN</div><h3>RINGKASAN PERKARA</h3><p>{{kasus.report}}</p><p><b>Catatan:</b> Periksa silang seluruh informasi sebelum membuat kesimpulan.</p></article>
<article class="paper-stack" style="transform:rotate(1deg)"><div class="paper-label">DOKUMEN 02 / DAFTAR SUBJEK</div><h3>DAFTAR ORANG TERKAIT</h3>{% for t in kasus.people %}<div class="suspect-paper"><b>{{loop.index}}. {{t[0]}}</b> <span>— {{t[1]}}</span><p>{{t[2]}}</p></div>{% endfor %}</article></div>
<aside><div class="photo-card"><div class="photo-placeholder">FOTO<br>LOKASI KEJADIAN</div><small>BUKTI VISUAL / LOKASI</small></div><div class="paper-note"><b>CATATAN PENYELIDIK</b><p>Jangan terpaku pada satu keterangan. Cari hubungan antara waktu, tempat, dan akses setiap orang.</p><small>— UNIT ANALISIS CASEFILE</small></div><div class="paper-note" style="background:#d8c5b0;transform:rotate(-2deg)"><b>INSTRUKSI</b><p>Buka dokumen bukti di setiap tingkat. Kesimpulan harus berdasarkan fakta, bukan dugaan.</p></div></aside></div>
<div class="level-folder"><div class="eyebrow">LANGKAH SELANJUTNYA / PILIH TINGKAT</div><h3>MULAI PEMERIKSAAN</h3><p class="sub">Pilih tingkat penyelidikan. Setiap tingkat membuka dokumen bukti yang berbeda.</p><div class="levels">{% for l in kasus.levels %}<div class="level"><div class="eyebrow">TINGKAT 0{{loop.index}}</div><b>{{l[0]}}</b><p class="meta">{{l[1]|length}} DOKUMEN BUKTI</p><a class="btn" href="{{url_for('mainkan',kid=kid,lid=loop.index0)}}">BUKA DOKUMEN →</a></div>{% endfor %}</div></div></section>
{% elif page=='main' %}
<div class="eyebrow">BERKAS 0{{kid+1}} / TINGKAT {{lid+1}} · RUANG REKONSTRUKSI</div><div class="sheet"><span class="tag">{{level[0]}}</span><h2>{{kasus.title}}</h2><div class="meta">{{kasus.place}} · {{kasus.time}}</div><p>{{kasus.brief}}</p></div>
<section class="simulator"><div class="eyebrow">REKONSTRUKSI BUKTI / ADEGAN INTERAKTIF</div><h3 id="scene-title">Adegan 1</h3><div class="sim-stage story-stage" data-case="{{kid}}"><div class="scene-backdrop"><div class="scene-window"></div><div class="scene-furniture"></div><div class="scene-prop" id="scene-prop">✦</div></div><div class="scene-actors">{% for t in kasus.people %}<div class="story-actor actor-{{loop.index}}" data-actor="{{loop.index0}}" style="--coat:{% if loop.index==1 %}#e58c65{% elif loop.index==2 %}#547f9a{% else %}#688b70{% endif %};--hair:{% if loop.index==1 %}#29221f{% elif loop.index==2 %}#17191c{% else %}#4b3024{% endif %}"><div class="actor-shadow"></div><div class="actor-head"><i class="actor-hair"></i><i class="actor-eye"></i><i class="actor-eye second"></i><i class="actor-nose"></i><i class="actor-mouth"></i></div><div class="actor-body"><i class="actor-collar"></i><i class="actor-badge"></i><i class="actor-arm left"></i><i class="actor-arm right"></i></div><div class="actor-leg left"></div><div class="actor-leg right"></div><span class="actor-name">{{t[0]}}</span></div>{% endfor %}</div><div class="scene-message" id="scene-message">Pesan: “Aku perlu ruang kosong untuk menyimpan properti.”</div><div class="scene-clue" id="scene-clue">✦</div><div class="scene-caption" id="scene-caption">Tekan PUTAR SIMULASI untuk melihat bukti diperagakan.</div></div><div class="scene-progress"><span id="scene-progress"></span></div><div class="scene-controls"><button type="button" id="scene-play">▶ PUTAR SIMULASI</button><button type="button" class="btn alt" id="scene-next">ADEGAN BERIKUTNYA →</button><button type="button" class="btn alt" id="scene-reset">↺ ULANGI</button></div></section>
<div class="sheet"><div class="rule"></div><h3>Dokumen bukti</h3>{% for b in level[1] %}<div class="evidence" data-evidence="{{loop.index0}}"><strong>DOKUMEN 0{{loop.index}} / {{b[0]}}</strong><p>{{b[1]}}</p><button type="button" class="btn alt evidence-play" data-index="{{loop.index0}}">▶ PERAGAKAN BUKTI INI</button></div>{% endfor %}<div class="notice"><b>CATATAN PENYELIDIK</b><br>{{level[2]}}</div><div class="rule"></div><h3>Kesimpulan penyelidikan</h3><p>Pilih orang yang paling sesuai dengan rangkaian bukti di atas.</p><form method="post" action="{{url_for('jawab',kid=kid,lid=lid)}}">{% for t in kasus.people %}<label class="choice"><input type="radio" name="pilihan" value="{{t[0].upper()}}" required>{{t[0]}} <span class="meta">— {{t[1]}}</span></label>{% endfor %}<button type="submit">KIRIM KESIMPULAN →</button></form></div>
{% elif page=='hasil' %}
<div class="eyebrow">LAPORAN PENUTUP / BERKAS 0{{kid+1}}</div><div class="sheet"><span class="tag">{{level_nama}}</span><h2>{{judul_hasil}}</h2><p>{{pesan}}</p><div class="rule"></div><div class="meta">NILAI PENYELIDIKAN</div><h1 style="font-size:58px;color:var(--gold)">{{skor}}<span style="font-size:20px"> / 100</span></h1><p>{{catatan}}</p><div class="notice"><b>REKOMENDASI TINGKAT BERIKUTNYA</b><br>{{rekomendasi}}</div><a class="btn" href="{{url_for('detail',kid=kid)}}">COBA TINGKAT LAIN</a><a class="btn alt" href="{{url_for('arsip')}}">KEMBALI KE ARSIP</a></div>
{% endif %}</main><footer>CASEFILE · SELURUH PERKARA, TOKOH, DAN KEJADIAN MERUPAKAN FIKSI</footer>
<script>
document.querySelectorAll('.grid .card,.suspect-paper,.evidence').forEach((el,i)=>el.style.setProperty('--i',i));

const caseId=Number(document.querySelector('.story-stage')?.dataset.case||0);
const caseScenes=[
 [
  ['15.45 · AULA RAMAI','Tiga panitia masih berada di aula. Piala terlihat di atas meja pajangan.','🏆',0,'idle'],
  ['16.02 · MENDEKATI PAJANGAN','Koordinator dekorasi berjalan mendekati meja dan memeriksa kain latar.','🏆',1,'walk'],
  ['16.08 · KAIN DIPINDAHKAN','Naya meraih kain dekorasi di dekat lemari piala.','🧣',1,'reach'],
  ['15.58 · PESAN DITULIS','Naya duduk di meja dan menulis pesan: ia membutuhkan ruang kosong untuk menyimpan properti.','✉️',1,'writing'],
  ['16.20 · KEHILANGAN DIKETAHUI','Meja pajangan kosong. Serat kain tertinggal sebagai petunjuk yang perlu diperiksa.','✦',2,'clue']
 ],
 [
  ['10.10 · PERPUSTAKAAN','Perpustakaan mulai sepi. Sebuah buku lama masih tersusun di rak.','📚',0,'idle'],
  ['10.16 · BUKU DIBUKA','Seorang anggota perpustakaan berjalan menuju rak dan menarik buku.','📚',2,'walk'],
  ['10.18 · AMPLOP TERSISIP','Tara menyelipkan amplop di antara halaman buku, lalu mengembalikannya ke rak.','✉️',2,'reach'],
  ['10.30 · SURAT DITEMUKAN','Surat tanpa nama pengirim ditemukan. Periksa tulisan dan kode di dalamnya.','✦',1,'clue']
 ],
 [
  ['00.05 · STUDIO KOSONG','Ruang siaran gelap. Komputer operator berada di meja kontrol.','🎙️',0,'idle'],
  ['00.11 · AKUN AKTIF','Operator masuk ke ruang kontrol dan mendekati komputer.','💻',1,'walk'],
  ['00.13 · REKAMAN BARU','Nando mengetik perintah pada komputer. File audio baru muncul di layar.','🎙️',1,'writing'],
  ['PAGI · LOG DIPERIKSA','Waktu pembuatan file tercatat pukul 00.13. Periksa log akses sebagai petunjuk.','✦',2,'clue']
 ],
 [
  ['09.00 · KORIDOR TIMUR','Koridor sekolah lengang. Loker nomor 27 tertutup rapat.','🔐',0,'idle'],
  ['09.07 · KODE DITEMUKAN','Seorang siswa mendekati loker dan memeriksa label angka.','🔢',1,'walk'],
  ['09.12 · KODE DICATAT','Citra menulis kode dari label loker ke buku catatannya.','🔢',1,'writing'],
  ['09.20 · FOTO LAMA','Kotak foto ditemukan. Kode di balik label menjadi petunjuk utama.','✦',2,'clue']
 ],
 [
  ['14.00 · SEBELUM GLADI','Naskah pentas berada di meja sutradara sebelum latihan dimulai.','📜',0,'idle'],
  ['14.08 · RUANG DITINGGALKAN','Seorang kru berjalan keluar sebentar. Naskah masih berada di meja.','📜',2,'walk'],
  ['14.12 · PESAN DITULIS','Alya menulis pesan bahwa ia belum menyetujui akhir cerita.','✉️',0,'writing'],
  ['14.16 · NASKAH DIPINDAHKAN','Naskah tidak lagi berada di meja sutradara.','📄',1,'reach'],
  ['14.20 · PETUNJUK TERTINGGAL','Salinan halaman dan jadwal latihan perlu dicocokkan dengan alibi para kru.','✦',2,'clue']
 ]
];
const sceneSteps=caseScenes[caseId]||caseScenes[0];
let sceneIndex=0,sceneTimer=null;
const titleEl=document.getElementById('scene-title'),captionEl=document.getElementById('scene-caption'),progressEl=document.getElementById('scene-progress');
const actors=[...document.querySelectorAll('.story-actor')],clueEl=document.getElementById('scene-clue'),propEl=document.getElementById('scene-prop');
const stageEl=document.querySelector('.story-stage');
if(stageEl) stageEl.classList.add('scene-case-'+caseId);
function showScene(i){
 sceneIndex=Math.max(0,Math.min(i,sceneSteps.length-1));
 const step=sceneSteps[sceneIndex]; if(!titleEl)return;
 titleEl.textContent=step[0];captionEl.textContent=step[1];propEl.textContent=step[2];
 progressEl.style.width=((sceneIndex+1)/sceneSteps.length*100)+'%';
 actors.forEach((a,j)=>{a.classList.remove('walking','reaching','writing','suspect-focus');a.style.left=['18%','50%','82%'][j];a.style.opacity='1';});
 clueEl.classList.remove('found');propEl.style.opacity='1';propEl.style.transform='';
 const actor=actors[step[3]];
 const message=document.getElementById('scene-message');if(message)message.classList.toggle('visible',step[4]==='writing');if(message && step[4]==='writing' && caseId!==0)message.textContent=step[1];
 if(step[4]==='writing'){actor.classList.add('writing');actor.style.left='48%';propEl.style.transform='translateY(8px) rotate(-5deg)';}
 if(step[4]==='walk'){actor.classList.add('walking');actor.style.left='48%';}
 if(step[4]==='reach'){actor.classList.add('reaching');actor.style.left='48%';propEl.style.transform='translateY(18px) rotate(12deg) scale(.92)';}
 if(step[4]==='clue'){actor.classList.add('suspect-focus');actor.style.left='70%';propEl.style.opacity='.25';clueEl.classList.add('found');}
 if(step[4]==='idle'){actors[0].style.left='30%';}
}
function stopScene(){if(sceneTimer){clearInterval(sceneTimer);sceneTimer=null;}const b=document.getElementById('scene-play');if(b)b.textContent='▶ LANJUTKAN SIMULASI';}
const play=document.getElementById('scene-play');
if(play){
 showScene(0);
 play.addEventListener('click',()=>{if(sceneTimer){stopScene();return;}if(sceneIndex===sceneSteps.length-1)showScene(0);play.textContent='Ⅱ JEDA';sceneTimer=setInterval(()=>{if(sceneIndex>=sceneSteps.length-1){stopScene();return;}showScene(sceneIndex+1);},3200);});
 document.getElementById('scene-next').addEventListener('click',()=>{stopScene();showScene(sceneIndex===sceneSteps.length-1?0:sceneIndex+1);});
 document.getElementById('scene-reset').addEventListener('click',()=>{stopScene();showScene(0);});
}
document.querySelectorAll('.evidence-play').forEach(btn=>btn.addEventListener('click',()=>{const n=Number(btn.dataset.index||0);stopScene();const target=Math.min(n+1,sceneSteps.length-1);showScene(target);captionEl.textContent='REKONSTRUKSI DOKUMEN: '+btn.closest('.evidence').querySelector('strong').textContent+' — '+btn.closest('.evidence').querySelector('p').textContent;}));
// Setiap tersangka memiliki rekonstruksi aktivitasnya sendiri, bukan hanya tokoh yang menjadi jawaban.
const suspectActions = [
 [
  [['15.50 · RAKA DI PANGGUNG','Raka memeriksa susunan acara dan memberi arahan kepada panitia.','📋','walk'],['16.00 · RAKA MENGATUR ACARA','Raka kembali ke sisi panggung untuk memastikan persiapan penutupan.','🎤','reach'],['16.20 · ALIBI RAKA','Aktivitas Raka di area panggung perlu dicocokkan dengan keterangan panitia.','📋','clue']],
  [['15.58 · NAYA MEMINJAM KUNCI','Naya datang ke gudang dekorasi dan memeriksa perlengkapan.','🔑','walk'],['16.08 · NAYA MEMINDAHKAN KAIN','Naya meraih gulungan kain merah di dekat lemari piala.','🧣','reach'],['16.12 · NAYA MENULIS PESAN','Naya duduk dan menulis pesan tentang ruang kosong untuk properti.','✉️','writing']],
  [['15.55 · BIMA MEMERIKSA DAFTAR','Bima membuka daftar peminjaman perlengkapan aula.','📒','writing'],['16.05 · BIMA DI AREA AULA','Bima memeriksa kunci dan perlengkapan di dekat lemari.','🔑','reach'],['16.20 · CATATAN BIMA','Daftar peminjaman Bima menjadi bagian dari pemeriksaan alibi.','📒','clue']]
 ],
 [
  [['10.05 · SALSA MENATA BUKU','Salsa berjalan di antara rak dan merapikan koleksi buku.','📚','walk'],['10.12 · SALSA MEMERIKSA ENSIKLOPEDIA','Salsa membuka buku koleksi lama untuk memeriksa susunannya.','📖','reach'],['10.20 · AKTIVITAS SALSA','Kegiatan Salsa di rak koleksi perlu dibandingkan dengan waktu surat ditemukan.','📚','clue']],
  [['10.10 · DITO DI PAPAN PENGUMUMAN','Dito menempelkan majalah dinding di gedung lain.','📌','reach'],['10.18 · DITO MENYELESAIKAN TUGAS','Dito merapikan lembar pengumuman dan meninggalkan papan.','📄','walk'],['10.30 · JADWAL DITO','Jadwal pemasangan majalah dinding menjadi pembanding alibi.','📌','clue']],
  [['10.08 · TARA DI RUANG ARSIP','Tara masuk ke ruang arsip dan mengambil buku inventaris.','🗂️','walk'],['10.16 · TARA MENYELIPKAN SURAT','Tara membuka ensiklopedia dan menyelipkan amplop di antara halaman.','✉️','reach'],['10.22 · TARA MENUTUP BUKU','Tara mengembalikan buku ke rak setelah menyimpan surat.','📚','writing']]
 ],
 [
  [['00.02 · MIRA MENYIAPKAN NASKAH','Mira memeriksa naskah pengumuman di meja studio.','📄','writing'],['00.06 · MIRA MEMERIKSA MIKROFON','Mira mengecek mikrofon sebelum meninggalkan ruang siaran.','🎙️','reach'],['PAGI · AKTIVITAS MIRA','Naskah milik Mira dibandingkan dengan file audio yang ditemukan.','📄','clue']],
  [['00.08 · NANDO MASUK STUDIO','Nando membuka ruang kontrol dan duduk di depan komputer operator.','💻','walk'],['00.13 · NANDO MENGOPERASIKAN KOMPUTER','Nando mengetik di komputer hingga file rekaman baru muncul.','🎙️','writing'],['00.14 · FILE TERSIMPAN','File baru tersimpan di folder siaran dan meninggalkan catatan waktu.','💾','clue']],
  [['17.00 · OKI MEMERIKSA AUDIO','Oki memeriksa sambungan mikrofon dan perangkat audio.','🎚️','reach'],['17.10 · OKI MENYELESAIKAN PEMERIKSAAN','Oki mencatat hasil pemeriksaan perangkat sebelum pulang.','📝','writing'],['MALAM · CATATAN TEKNISI','Waktu pemeriksaan Oki dibandingkan dengan log akses tengah malam.','📝','clue']]
 ],
 [
  [['09.00 · FAREL MEMERIKSA FOTO','Farel membuka daftar arsip foto klub fotografi.','📷','writing'],['09.08 · FAREL MENATA ARSIP','Farel menyusun foto lama ke dalam map dokumentasi.','🗂️','reach'],['09.20 · DAFTAR FOTO FAREL','Daftar arsip Farel diperiksa untuk mencari kecocokan foto.','📷','clue']],
  [['09.05 · CITRA MENELITI KODE','Citra berjalan ke loker 27 dan memeriksa label angka.','🔢','walk'],['09.12 · CITRA MENCATAT KODE','Citra menulis kode loker ke buku penelitian sejarahnya.','✍️','writing'],['09.20 · CITRA MEMERIKSA KOTAK FOTO','Citra mencocokkan kode dengan catatan sejarah sekolah.','📦','reach']],
  [['09.02 · GILANG MEMERIKSA LOKER','Gilang memeriksa catatan pemakaian loker di koridor.','📒','walk'],['09.10 · GILANG MENCATAT AKSES','Gilang menulis nomor loker yang diperiksa.','✍️','writing'],['09.20 · CATATAN PENGURUS LOKER','Catatan akses Gilang menjadi bahan pemeriksaan.','📒','clue']]
 ],
 [
  [['14.02 · ALYA MEMBACA NASKAH','Alya membaca naskah dan menandai dialog yang ingin direvisi.','📜','writing'],['14.12 · ALYA MENULIS PESAN','Alya menulis bahwa ia belum menyetujui akhir cerita.','✉️','writing'],['14.16 · ALYA MEMBAWA TAS KOSTUM','Alya bergerak ke area kostum setelah latihan tertunda.','👜','reach']],
  [['14.04 · RENO MENATA PANGGUNG','Reno memindahkan properti ke sisi panggung.','🎭','reach'],['14.10 · RENO MEMERIKSA PROPERTI','Reno berjalan memeriksa susunan properti setelah latihan.','📦','walk'],['14.20 · DAFTAR PROPERTI RENO','Daftar pemindahan properti diperiksa sebagai pembanding.','📋','clue']],
  [['14.03 · VINA MENYIAPKAN SALINAN','Vina membuka map berisi salinan naskah dan jadwal latihan.','📄','reach'],['14.11 · VINA MEMERIKSA HALAMAN','Vina menghitung halaman salinan untuk memastikan kelengkapannya.','📑','writing'],['14.20 · SALINAN VINA','Salinan lengkap milik Vina dibandingkan dengan naskah asli.','📄','clue']]
 ]
];
function playSuspectSimulation(index, card){
 stopScene();
 const who=card.querySelector('b')?.textContent||'Tersangka';
 const profile=card.querySelector('p')?.textContent||'';
 const steps=(suspectActions[caseId]||suspectActions[0])[index]||[];
 actors.forEach((a,j)=>{a.classList.remove('walking','reaching','writing','suspect-focus');a.style.opacity=j===index?'1':'.22';a.style.left=j===index?'48%':['18%','50%','82%'][j];});
 let n=0;
 function renderSuspectStep(){
  const st=steps[n]; if(!st)return;
  actors.forEach(a=>a.classList.remove('walking','reaching','writing','suspect-focus'));
  const actor=actors[index]; if(actor){actor.classList.add('suspect-focus');actor.classList.add(st[3]==='walk'?'walking':st[3]==='reach'?'reaching':st[3]==='writing'?'writing':'suspect-focus');actor.style.left='48%';}
  titleEl.textContent=who+' · '+st[0];captionEl.textContent=st[1]+' '+(n===2?'Keterangan tersangka: '+profile:'');
  propEl.textContent=st[2];propEl.style.opacity='1';clueEl.classList.toggle('found',st[3]==='clue');
  progressEl.style.width=((n+1)/steps.length*100)+'%';
  const msg=document.getElementById('scene-message');if(msg){msg.textContent=st[1];msg.classList.add('visible');}
 }
 renderSuspectStep();
 const next=document.getElementById('scene-next');
 if(next) next.onclick=()=>{stopScene();n=(n+1)%steps.length;renderSuspectStep();};
 const playBtn=document.getElementById('scene-play');
 if(playBtn) playBtn.onclick=()=>{if(sceneTimer){stopScene();return;}playBtn.textContent='Ⅱ JEDA';sceneTimer=setInterval(()=>{if(n>=steps.length-1){stopScene();return;}n++;renderSuspectStep();},2600);};
 const reset=document.getElementById('scene-reset');if(reset)reset.onclick=()=>{stopScene();n=0;renderSuspectStep();};
}
document.querySelectorAll('.suspect-visual').forEach((card,i)=>{
 card.style.cursor='pointer';card.setAttribute('role','button');card.setAttribute('aria-label','Putar simulasi tersangka '+(card.querySelector('b')?.textContent||''));
 card.addEventListener('click',()=>playSuspectSimulation(i,card));
});
clueEl?.addEventListener('click',()=>{captionEl.textContent='PETUNJUK DITEMUKAN — periksa dokumen laporan dan cocokkan dengan keterangan para tersangka.';clueEl.classList.add('found');});

</script></body></html>"""

def jumlah_bukti_rekursif(bukti, indeks=0):
    if indeks >= len(bukti):
        return 0
    return 10 + jumlah_bukti_rekursif(bukti, indeks + 1)

def rekomendasi_level_greedy(level_selesai):
    """Greedy: pilih tingkat pertama yang belum diselesaikan menurut urutan prioritas."""
    for nama in ["PEMULA", "PENYELIDIK", "AHLI"]:
        if nama not in level_selesai:
            return nama
    return "SEMUA TINGKAT SELESAI"

def hitung_skor_dp(jumlah_bukti, level_index):
    dp = [0] * (jumlah_bukti + 1)
    for i in range(1, jumlah_bukti + 1):
        dp[i] = max(dp[i - 1], i * 15 + level_index * 5)
    return min(100, dp[jumlah_bukti])

def halaman(page, **data):
    return render_template_string(HTML, page=page, selesai=len(session.get("perkara_selesai", [])), **data)

@app.route("/")
def beranda():
    return halaman("home")

@app.route("/arsip")
def arsip():
    return halaman("arsip", kasus=CASES)

@app.route("/perkara/<int:kid>")
def detail(kid):
    if not 0 <= kid < len(CASES):
        abort(404)
    selesai = session.get("perkara_selesai", [])
    if kid > len(selesai):
        return redirect(url_for("arsip"))
    return halaman("detail", kasus=CASES[kid], kid=kid)

@app.route("/mainkan/<int:kid>/<int:lid>")
def mainkan(kid, lid):
    if not (0 <= kid < len(CASES) and 0 <= lid < 3):
        abort(404)
    if kid > len(session.get("perkara_selesai", [])):
        return redirect(url_for("arsip"))
    return halaman("main", kasus=CASES[kid], level=CASES[kid]["levels"][lid], kid=kid, lid=lid)

@app.route("/jawab/<int:kid>/<int:lid>", methods=["POST"])
def jawab(kid, lid):
    if not (0 <= kid < len(CASES) and 0 <= lid < 3):
        abort(404)
    kasus, level = CASES[kid], CASES[kid]["levels"][lid]
    pilihan = request.form.get("pilihan", "").strip().upper()
    valid = [t[0].upper() for t in kasus["people"]]
    if pilihan not in valid:
        return redirect(url_for("mainkan", kid=kid, lid=lid))
    benar = pilihan == kasus["answer"]
    nilai_rekursif = jumlah_bukti_rekursif(level[1])
    nilai_dp = hitung_skor_dp(len(level[1]), lid)
    skor = min(100, nilai_dp + (10 if benar else 0))
    level_selesai = session.get("level_selesai_" + str(kid), [])
    if benar and level[0] not in level_selesai:
        level_selesai.append(level[0])
        session["level_selesai_" + str(kid)] = level_selesai
    rekomendasi = rekomendasi_level_greedy(level_selesai)
    if benar:
        selesai = session.get("perkara_selesai", [])
        if kid not in selesai:
            selesai.append(kid)
            session["perkara_selesai"] = selesai
        judul, pesan = "PERKARA TERUNGKAP", f"Kesimpulan tepat. Rangkaian bukti mengarah kepada {kasus['answer'].title()}."
        catatan = f"Kamu menghubungkan {len(level[1])} dokumen bukti. Nilai analisis rekursif: {nilai_rekursif}."
    else:
        judul, pesan = "KESIMPULAN BELUM TEPAT", "Ada bagian rangkaian bukti yang belum cocok. Baca kembali dokumen dan coba lagi."
        catatan = f"Nilai analisis bukti: {nilai_rekursif}. Kamu masih bisa mencoba lagi."
    return halaman("hasil", kid=kid, level_nama=level[0], judul_hasil=judul, pesan=pesan, skor=skor, catatan=catatan, rekomendasi=rekomendasi)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)