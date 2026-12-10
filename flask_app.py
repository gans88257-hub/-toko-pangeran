from flask import Flask, render_template_string, request, redirect, session, jsonify
import urllib.parse, random, json, os

app = Flask(__name__)
app.secret_key = "pangeran777"
WA_NUMBER = "6289681720573"
ADMIN_PASSWORD = "pangeran123"

# === SETTING CS - BISA DIGANTI DI ADMIN ===
CS_SETTING = {"nama": "Pangeran", "foto": "https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=200", "status": "Online • Fast Respon 1-5 Menit"}
# Foto default pake foto cowok, nanti ganti di Admin -> Setting CS pake foto lu!

PRODUK_DEFAULT = [
    {"id": 1, "kat": "Diamond FF", "nama": "Diamond FF 70 Diamond", "harga": 10000, "harga_coret": 15000, "stok": 100, "label": "BEST SELLER", "img": "https://images.unsplash.com/photo-1542751371-adc38448a05e?w=800", "desc": "Proses 1-5 Menit • Resmi • Garansi."},
    {"id": 2, "kat": "Diamond FF", "nama": "Diamond FF 140 Diamond", "harga": 19000, "harga_coret": 25000, "stok": 100, "label": "DISKON", "img": "https://images.unsplash.com/photo-1542751371-adc38448a05e?w=800", "desc": "Proses 1-5 Menit • Resmi."},
    {"id": 3, "kat": "Diamond FF", "nama": "Diamond FF 355 Diamond", "harga": 47000, "harga_coret": 60000, "stok": 80, "label": "", "img": "https://images.unsplash.com/photo-1542751371-adc38448a05e?w=800", "desc": "Proses 1-5 Menit • Resmi."},
    {"id": 4, "kat": "Diamond FF", "nama": "Diamond FF 720 Diamond", "harga": 95000, "harga_coret": 120000, "stok": 50, "label": "HEMAT", "img": "https://images.unsplash.com/photo-1542751371-adc38448a05e?w=800", "desc": "Proses 1-5 Menit • Resmi."},
    {"id": 5, "kat": "Diamond ML", "nama": "Diamond ML 86 Diamond", "harga": 22000, "harga_coret": 28000, "stok": 100, "label": "BEST SELLER", "img": "https://images.unsplash.com/photo-1511512578047-dfb367046420?w=800", "desc": "Proses 1-10 Menit • Legal."},
    {"id": 6, "kat": "Diamond ML", "nama": "Diamond ML 172 Diamond", "harga": 43000, "harga_coret": 52000, "stok": 90, "label": "", "img": "https://images.unsplash.com/photo-1511512578047-dfb367046420?w=800", "desc": "Proses 1-10 Menit • Legal."},
    {"id": 7, "kat": "Diamond ML", "nama": "Diamond ML 257 Diamond", "harga": 64000, "harga_coret": 78000, "stok": 70, "label": "DISKON", "img": "https://images.unsplash.com/photo-1511512578047-dfb367046420?w=800", "desc": "Proses 1-10 Menit • Legal."},
    {"id": 8, "kat": "Diamond ML", "nama": "Diamond ML 515 Diamond", "harga": 128000, "harga_coret": 155000, "stok": 40, "label": "", "img": "https://images.unsplash.com/photo-1511512578047-dfb367046420?w=800", "desc": "Proses 1-10 Menit • Legal."},
    {"id": 9, "kat": "Diamond PUBG", "nama": "UC PUBG 60 UC", "harga": 15000, "harga_coret": 20000, "stok": 100, "label": "", "img": "https://images.unsplash.com/photo-1560253023-3ec5d502959f?w=800", "desc": "Proses Cepat • Resmi."},
    {"id": 10, "kat": "Diamond PUBG", "nama": "UC PUBG 325 UC", "harga": 75000, "harga_coret": 90000, "stok": 60, "label": "BEST SELLER", "img": "https://images.unsplash.com/photo-1560253023-3ec5d502959f?w=800", "desc": "Proses Cepat • Resmi."},
    {"id": 11, "kat": "Followers", "nama": "Followers TikTok 1000 Followers", "harga": 18000, "harga_coret": 25000, "stok": 999, "label": "VIRAL", "img": "https://images.unsplash.com/photo-1611162617213-7d7a39e9b1d7?w=800", "desc": "Permanen • Garansi Refill 30 Hari."},
    {"id": 12, "kat": "Followers", "nama": "Followers IG 1000 Followers", "harga": 22000, "harga_coret": 30000, "stok": 999, "label": "", "img": "https://images.unsplash.com/photo-1611162616305-c69b3fa7fbe0?w=800", "desc": "Permanen • Real Indo."},
    {"id": 13, "kat": "Followers", "nama": "Like TikTok 1000 Like", "harga": 12000, "harga_coret": 18000, "stok": 999, "label": "", "img": "https://images.unsplash.com/photo-1611162617213-7d7a39e9b1d7?w=800", "desc": "Proses 5-30 Menit."},
    {"id": 14, "kat": "Followers", "nama": "Views TikTok 10K Views", "harga": 8000, "harga_coret": 12000, "stok": 999, "label": "MURAH", "img": "https://images.unsplash.com/photo-1611162617213-7d7a39e9b1d7?w=800", "desc": "Naikin FYP • Cepat."},
    {"id": 15, "kat": "Coin TikTok", "nama": "Coin TikTok 70 Coin", "harga": 18000, "harga_coret": 22000, "stok": 200, "label": "", "img": "https://images.unsplash.com/photo-1611162617213-7d7a39e9b1d7?w=800", "desc": "Bisa Buat Gift • Resmi."},
    {"id": 16, "kat": "Coin TikTok", "nama": "Coin TikTok 350 Coin", "harga": 85000, "harga_coret": 100000, "stok": 150, "label": "BEST SELLER", "img": "https://images.unsplash.com/photo-1611162617213-7d7a39e9b1d7?w=800", "desc": "Bisa Buat Gift • Resmi."},
    {"id": 17, "kat": "Coin TikTok", "nama": "Coin TikTok 700 Coin", "harga": 165000, "harga_coret": 190000, "stok": 80, "label": "", "img": "https://images.unsplash.com/photo-1611162617213-7d7a39e9b1d7?w=800", "desc": "Bisa Buat Gift • Resmi."},
    {"id": 18, "kat": "Akun Game", "nama": "Akun FF Sultan - Full SG2", "harga": 250000, "harga_coret": 400000, "stok": 3, "label": "SULTAN", "img": "https://images.unsplash.com/photo-1542751371-adc38448a05e?w=800", "desc": "Full SS di WA • No HB • Garansi."},
    {"id": 19, "kat": "Akun Game", "nama": "Akun ML Sultan - Skin Collector", "harga": 350000, "harga_coret": 500000, "stok": 2, "label": "SULTAN", "img": "https://images.unsplash.com/photo-1511512578047-dfb367046420?w=800", "desc": "Full SS di WA • Aman."},
    {"id": 20, "kat": "Akun Game", "nama": "Akun FF Pemula - Murah", "harga": 45000, "harga_coret": 70000, "stok": 10, "label": "MURAH", "img": "https://images.unsplash.com/photo-1542751371-adc38448a05e?w=800", "desc": "Cocok Buat Pemula."},
]

def load_produk():
    try:
        if os.path.exists("produk.json"):
            with open("produk.json") as f: return json.load(f)
    except: pass
    return [dict(x) for x in PRODUK_DEFAULT]

def load_cs():
    try:
        if os.path.exists("cs.json"):
            with open("cs.json") as f: return json.load(f)
    except: pass
    return dict(CS_SETTING)

def save_produk(data):
    try:
        with open("produk.json","w") as f: json.dump(data,f)
    except: pass
def save_cs(data):
    try:
        with open("cs.json","w") as f: json.dump(data,f)
    except: pass

CHAT = []
ADMIN_ONLINE = {"online": False}
VOUCHER = {"PANGERAN10": 0.10, "SULTAN20": 0.20, "BARU5K": 5000, "FIA10": 0.10, "FIA20": 0.20}
VOUCHER_DESC = {"PANGERAN10": "Diskon 10% Semua Produk", "SULTAN20": "Diskon 20% Akun Sultan & Diamond 500+", "BARU5K": "Potong Rp 5.000 buat pembeli baru", "FIA10": "Diskon 10% Khusus Diamond FF - Voucher FIA", "FIA20": "Diskon 20% Khusus Followers TikTok - Voucher FIA"}
KATEGORI = ["Semua", "Diamond FF", "Diamond ML", "Diamond PUBG", "Followers", "Coin TikTok", "Akun Game"]

def wa_link(pesan):
    return "https://wa.me/" + WA_NUMBER + "?text=" + urllib.parse.quote(pesan)

def bot_jawab(t):
    t_low = t.lower()
    produk = load_produk()
    # 1. CS PINTER PRODUK - Kalau customer nyebut nama produk, langsung jawab dari data produk beneran!
    # Contoh: "followers tiktok", "diamond ff", "akun ml", "coin", "uc pubg", "like tiktok"
    keywords = [
        ("followers tiktok", "Followers"), ("followers ig", "Followers"), ("followers", "Followers"),
        ("diamond ff", "Diamond FF"), ("diamond ml", "Diamond ML"), ("diamond", "Diamond FF"),
        ("ff", "Diamond FF"), ("ml", "Diamond ML"), ("mobile legend", "Diamond ML"),
        ("pubg", "Diamond PUBG"), ("uc", "Diamond PUBG"),
        ("coin", "Coin TikTok"), ("like", "Followers"), ("views", "Followers"),
        ("akun ff", "Akun Game"), ("akun ml", "Akun Game"), ("akun", "Akun Game"),
        ("tiktok", "Followers"), ("ig", "Followers"), ("instagram", "Followers"),
    ]
    for kw, kat in keywords:
        if kw in t_low:
            # Cari produk yang kategorinya sama
            cocok = [p for p in produk if p["kat"] == kat]
            if "tiktok" in t_low and "followers" in t_low:
                cocok = [p for p in produk if "Followers TikTok" in p["nama"]]
            if "ig" in t_low and "followers" in t_low:
                cocok = [p for p in produk if "Followers IG" in p["nama"]]
            if cocok:
                j = f"✅ <b>ADA kak! {kat} ready!</b><br><br>"
                for p in cocok[:4]:
                    j += f"• {p['nama']} = <b>Rp {p['harga']:,}</b> (dari Rp {p['harga_coret']:,}) • Stok {p['stok']}<br>"
                j += f"<br>{cocok[0]['desc']}<br><br>Mau order yang mana? Pencet <a href='/?kat={kat}'>Lihat {kat} →</a> atau ketik 'cara order' ya!"
                return j
    if "harga" in t_low or "berapa" in t_low:
        return "💎 <b>Harga Paling Laris:</b><br>• FF 70 DM = Rp 10.000 | 140 DM Rp 19.000<br>• ML 86 DM = Rp 22.000 | 172 DM Rp 43.000<br>• Followers TikTok 1000 = Rp 18.000<br>• Coin 70 = Rp 18.000 | 350 = Rp 85.000<br><br>Ketik nama produknya aja, contoh: 'followers tiktok', 'diamond ff', 'akun ml'!"
    if "stok" in t_low or "ready" in t_low or "ada" in t_low:
        return "✅ <b>Stok READY semua kak!</b> Diamond, Followers, Coin, Akun Game semua ready. Akun Sultan tinggal 2-3 aja, buruan!"
    if "cara" in t_low and ("order" in t_low or "beli" in t_low): return "🛒 <b>Cara Order:</b><br>1. Pencet BELI SEKARANG<br>2. Isi ID Game / Username<br>3. Pilih DANA / GoPay / OVO / Seabank<br>4. Transfer<br>5. Konfirmasi WA<br>6. Diproses 1-10 menit!"
    if "bayar" in t_low or "dana" in t_low or "gopay" in t_low or "ovo" in t_low or "seabank" in t_low: return "💳 <b>Pembayaran:</b><br>💙 DANA: <b>0895341345935</b><br>💚 GoPay: <b>0895341345935</b><br>💜 OVO: <b>0895341345935</b><br>🏦 Seabank: <b>901558398761</b> a.n Pangeranstore"
    if "lama" in t_low or "kapan" in t_low or "proses" in t_low: return "⏰ Diamond 1-10 menit, Coin 1-5 menit, Followers 5-30 menit, Akun Game langsung via WA setelah bayar."
    if "voucher" in t_low or "diskon" in t_low or "promo" in t_low or "fia" in t_low: return "🎟️ <b>Voucher Aktif:</b><br>• <b>PANGERAN10</b> = Diskon 10% Semua<br>• <b>SULTAN20</b> = Diskon 20% Sultan<br>• <b>BARU5K</b> = Potong 5rb<br>• <b>FIA10</b> = Diskon 10% Diamond FF (Voucher FIA!)<br>• <b>FIA20</b> = Diskon 20% Followers TikTok (Voucher FIA!)<br><br>Pake di Checkout ya kak!"
    if "salah" in t_low and "id" in t_low: return "⚠️ Salah ID? Kalau BELUM diproses, chat admin biar dibatalin GRATIS. Kalau udah masuk, ga bisa ditarik lagi ya."
    if "belum masuk" in t_low or "refund" in t_low or "komplain" in t_low: return "😔 Maaf kak! Kirim ke admin: Order ID + bukti transfer + ID Game. Nanti dicek & diproses ulang / refund 100%. Aku panggil admin ya!"
    if "halo" in t_low or "hai" in t_low or "halo ka" in t_low: return "Halo kak! 👋 Mau top up apa? Ketik aja 'followers tiktok' / 'diamond ff' / 'coin' / 'akun ml', aku langsung kasih harganya!"
    if "makasih" in t_low or "thank" in t_low: return "Sama-sama kak! 🥰 Makasih udah belanja di pangeranstore! Pake voucher FIA10 / FIA20 buat order berikutnya ya!"
    return None

NAV = """
<div style="position:fixed;bottom:0;left:0;right:0;background:#fff;display:flex;border-top:1px solid #eee;z-index:100;padding:8px 0 10px">
<a href="/" style="flex:1;text-align:center;text-decoration:none;color:#111;font-size:11px;font-weight:700">🏠<br>Beranda</a>
<a href="/keranjang" style="flex:1;text-align:center;text-decoration:none;color:#666;font-size:11px">🛒<br>Keranjang<br><b style='color:#EA580C'>({{cart_count}})</b></a>
<a href="/voucher" style="flex:1;text-align:center;text-decoration:none;color:#666;font-size:11px">🎟️<br>Voucher</a>
<a href="/cs" style="flex:1;text-align:center;text-decoration:none;color:#666;font-size:11px">💬<br>CS Live</a>
</div>
"""

HTML_HOME = """
<!DOCTYPE html><html><head><meta name="viewport" content="width=device-width, initial-scale=1"><title>pangeranstore</title>
<style>*{box-sizing:border-box}body{font-family:sans-serif;margin:0;background:#FFF7ED;padding-bottom:70px}
.top{background:#111;color:#fff;padding:8px;text-align:center;font-size:12px}.header{background:#fff;padding:14px 14px 8px;position:sticky;top:0;z-index:10;box-shadow:0 2px 8px rgba(0,0,0,.06)}
.logo{font-weight:900;font-size:22px}.logo span{color:#F97316}.search{width:100%;padding:11px;border:1px solid #eee;border-radius:12px;margin:10px 0;background:#F8F8F8}
.cats{display:flex;gap:8px;overflow-x:auto;padding-bottom:6px}.cats a{white-space:nowrap;padding:8px 14px;border-radius:20px;background:#FFF1E6;text-decoration:none;color:#333;font-size:13px;font-weight:600}.cats a.active{background:#111;color:#fff}
.banner{background:linear-gradient(135deg,#111,#F97316);color:#fff;margin:14px;border-radius:16px;padding:18px}.banner h2{margin:0;font-size:22px}.banner p{font-size:13px;opacity:.9}.banner .btn{background:#fff;color:#111;padding:10px 16px;border-radius:10px;display:inline-block;margin-top:10px;text-decoration:none;font-weight:800;font-size:13px}
.sec{padding:0 14px}.sec h3{margin:14px 0 8px;font-size:16px}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:12px;padding:0 14px 20px}.card{background:#fff;border-radius:14px;overflow:hidden;box-shadow:0 2px 10px rgba(0,0,0,.06)}
.card img{width:100%;height:130px;object-fit:cover}.info{padding:10px}.badge{background:#FEF3C7;color:#92400E;font-size:10px;padding:3px 7px;border-radius:20px;font-weight:800}
.nama{font-size:13px;font-weight:700;margin:6px 0;min-height:32px}.desc{font-size:11px;color:#888}.harga{color:#EA580C;font-weight:900;font-size:15px}.coret{color:#aaa;font-size:11px;text-decoration:line-through}
.btn-beli{display:block;background:#EA580C;color:#fff;text-align:center;padding:11px;border-radius:9px;text-decoration:none;font-size:13px;font-weight:800;margin-top:8px}
.btn-cart{display:block;background:#fff;color:#111;border:1px solid #111;text-align:center;padding:9px;border-radius:9px;text-decoration:none;font-size:12px;font-weight:700;margin-top:6px}
.footer{text-align:center;padding:20px;color:#999;font-size:11px}
</style></head><body>
<div class="top">🔥 SUNSET SALE - Diskon Sampai 40% Hari Ini! + Voucher FIA! 🔥</div>
<div class="header"><div class="logo">pangeran<span>store</span> 👑</div><div style="font-size:12px;color:#666">Top Up Game • Followers • Coin - Murah & Cepat</div>
<form method="GET" action="/"><input class="search" name="q" value="{{q}}" placeholder="🔍 Cari Diamond, Followers, Coin..."></form>
<div class="cats">{% for k in kategori %}<a href="/?kat={{k}}" class="{{'active' if kat==k else ''}}">{{k}}</a>{% endfor %}</div></div>
<div class="banner"><div style="font-size:11px;background:#fff;color:#111;display:inline-block;padding:4px 8px;border-radius:20px;font-weight:800">⭐ RATING 4.9 • 10.000+ TRANSAKSI • VOUCHER FIA!</div>
<h2>SUNSET SALE<br>Diskon Gede-Gedean!</h2><p>Pake voucher FIA10 buat Diamond FF, FIA20 buat Followers TikTok! Proses 1 menit langsung masuk!</p><a class="btn" href="/voucher">🎟️ Klaim Voucher FIA →</a></div>
<div class="sec"><h3>🔥 Produk Terlaris - Pencet Fotonya!</h3></div>
<div class="grid">{% for p in produk %}
<div class="card"><a href="/produk/{{p.id}}"><img src="{{p.img}}"></a><div class="info">
{% if p.label %}<span class="badge">{{p.label}}</span>{% endif %}
<a href="/produk/{{p.id}}" style="text-decoration:none;color:#111"><div class="nama">{{p.nama}}</div></a>
<div class="desc">{{p.desc[:40]}}... • Stok {{p.stok}}</div>
<div><span class="harga">Rp {{ "{:,}".format(p.harga) }}</span> <span class="coret">Rp {{ "{:,}".format(p.harga_coret) }}</span></div>
<a class="btn-beli" href="/beli-sekarang/{{p.id}}">⚡ BELI SEKARANG</a>
<a class="btn-cart" href="/tambah/{{p.id}}">+ Keranjang</a>
</div></div>{% endfor %}</div>
<div class="footer">© 2026 pangeranstore • Semarang<br>Payment: DANA • OVO • GoPay • Seabank</div>
""" + NAV + """</body></html>
"""

HTML_DETAIL = """
<!DOCTYPE html><html><head><meta name="viewport" content="width=device-width, initial-scale=1"><title>{{p.nama}}</title>
<style>body{font-family:sans-serif;margin:0;background:#FFF7ED;padding-bottom:90px}img{width:100%;height:280px;object-fit:cover}.box{background:#fff;padding:16px;margin:12px;border-radius:14px}.harga{color:#EA580C;font-size:22px;font-weight:900}.coret{color:#aaa;text-decoration:line-through}.btn{display:block;text-align:center;padding:14px;border-radius:12px;text-decoration:none;font-weight:800;margin-top:10px}</style></head><body>
<a href="/" style="display:block;padding:12px;color:#111;text-decoration:none">← Balik ke Toko</a>
<img src="{{p.img}}">
<div class="box"><span style="background:#FEF3C7;padding:4px 8px;border-radius:20px;font-size:11px;font-weight:800">{{p.label}} • {{p.kat}}</span>
<h2 style="margin:8px 0">{{p.nama}}</h2><div>⭐ 4.9 • Terjual 1.2rb+ • Stok {{p.stok}}</div>
<div style="margin-top:10px"><span class="harga">Rp {{ "{:,}".format(p.harga) }}</span> <span class="coret">Rp {{ "{:,}".format(p.harga_coret) }}</span></div>
<p style="color:#555;line-height:1.6">{{p.desc}}</p>
<a class="btn" style="background:#EA580C;color:#fff" href="/beli-sekarang/{{p.id}}">⚡ BELI SEKARANG</a>
<a class="btn" style="background:#fff;color:#111;border:1px solid #111" href="/tambah/{{p.id}}">+ Tambah Keranjang</a>
<a class="btn" style="background:#25D366;color:#fff" href="/cs">💬 Tanya CS Live</a>
</div>
""" + NAV + """</body></html>
"""

HTML_CHECKOUT = """
<!DOCTYPE html><html><head><meta name="viewport" content="width=device-width, initial-scale=1"><title>Checkout</title>
<style>body{font-family:sans-serif;padding:14px;background:#FFF7ED;padding-bottom:90px}.card{background:#fff;padding:14px;border-radius:12px;margin-bottom:12px}input{width:100%;padding:12px;margin-bottom:8px;border:1px solid #ddd;border-radius:10px;box-sizing:border-box}
.pay{border:2px solid #eee;border-radius:12px;padding:12px;margin-bottom:8px;display:block}.pay input{width:auto}.pay b{font-size:15px}.btn{background:#EA580C;color:#fff;padding:15px;display:block;text-align:center;border-radius:12px;text-decoration:none;font-weight:800;border:none;width:100%;font-size:16px}</style></head><body>
<a href="/" style="color:#111;text-decoration:none">← Balik</a><h2>💳 Checkout</h2>
<div class="card"><b>Ringkasan Pesanan</b><hr>{% for i in items %}<div style="display:flex;justify-content:space-between;margin-bottom:6px"><span>{{i.nama}} x{{i.qty}}</span><b>Rp {{ "{:,}".format(i.harga*i.qty) }}</b></div>{% endfor %}
<p>Subtotal: Rp {{ "{:,}".format(total) }}</p>
{% if diskon>0 %}<p style="color:green">Voucher {{kode}}: -Rp {{ "{:,}".format(diskon) }}</p>{% endif %}
<h3>Total Bayar: Rp {{ "{:,}".format(total-diskon) }}</h3>
<form method="POST" action="/pakai-voucher" style="display:flex;gap:8px"><input name="kode" placeholder="Kode Voucher: FIA10 / FIA20 / PANGERAN10" style="flex:1"><button style="background:#111;color:#fff;padding:12px;border:none;border-radius:10px;font-weight:800">Pakai</button></form>
<p style="font-size:12px;color:#888">Voucher FIA: FIA10 (FF), FIA20 (Followers TikTok)</p></div>
<form method="POST" action="/buat-pesanan">
<div class="card"><b>1. Data Pembeli</b><br><br>
<input name="nama" placeholder="Nama Kamu" required>
<input name="idgame" placeholder="ID Game / Username TikTok / IG (Wajib!)" required>
<input name="wa" placeholder="Nomor WA Kamu (08...)" required></div>
<div class="card"><b>2. Pilih Metode Pembayaran</b><br><br>
<label class="pay"><input type="radio" name="bayar" value="DANA" checked> 💙 <b>DANA</b> - 0895341345935 <br><span style="font-size:12px;color:#888">a.n Pangeranstore</span></label>
<label class="pay"><input type="radio" name="bayar" value="OVO"> 💜 <b>OVO</b> - 0895341345935 <br><span style="font-size:12px;color:#888">a.n Pangeranstore</span></label>
<label class="pay"><input type="radio" name="bayar" value="GoPay"> 💚 <b>GoPay</b> - 0895341345935 <br><span style="font-size:12px;color:#888">a.n Pangeranstore</span></label>
<label class="pay"><input type="radio" name="bayar" value="Seabank"> 🏦 <b>Seabank</b> - 901558398761 <br><span style="font-size:12px;color:#888">a.n Pangeranstore</span></label>
</div>
<button class="btn" type="submit">BUAT PESANAN & LIHAT CARA BAYAR →</button>
</form>
""" + NAV + """</body></html>
"""

HTML_SUKSES = """
<!DOCTYPE html><html><head><meta name="viewport" content="width=device-width, initial-scale=1"><title>Pesanan Dibuat</title>
<style>body{font-family:sans-serif;padding:16px;background:#FFF7ED;text-align:center;padding-bottom:90px}.card{background:#fff;padding:18px;border-radius:14px;text-align:left}.btn{display:block;padding:14px;border-radius:12px;text-decoration:none;font-weight:800;margin-top:10px}</style>
<script>function salin(t){navigator.clipboard.writeText(t);alert('Nomor berhasil disalin: '+t)}</script></head><body>
<h1 style="font-size:50px;margin:10px">✅</h1><h2>Pesanan Berhasil Dibuat!</h2><p style="color:#666">Order ID: <b>{{order_id}}</b></p>
<div class="card"><b>Detail Pesanan:</b><hr>{% for i in items %}<div>{{i.nama}} x{{i.qty}} - Rp {{ "{:,}".format(i.harga*i.qty) }}</div>{% endfor %}
<hr><p>Nama: {{nama}}<br>ID/Username: {{idgame}}<br>Metode: <b>{{bayar}}</b></p>
<h3>Total Bayar: Rp {{ "{:,}".format(total) }}</h3>
<h3>Silahkan Transfer ke:</h3>
{% if bayar=='DANA' %}<p>💙 <b>DANA: 0895341345935</b> <button onclick="salin('0895341345935')">Salin</button><br>a.n Pangeranstore</p>
{% elif bayar=='OVO' %}<p>💜 <b>OVO: 0895341345935</b> <button onclick="salin('0895341345935')">Salin</button><br>a.n Pangeranstore</p>
{% elif bayar=='GoPay' %}<p>💚 <b>GoPay: 0895341345935</b> <button onclick="salin('0895341345935')">Salin</button><br>a.n Pangeranstore</p>
{% else %}<p>🏦 <b>Seabank: 901558398761</b> <button onclick="salin('901558398761')">Salin</button><br>a.n Pangeranstore</p>{% endif %}
<a class="btn" style="background:#25D366;color:#fff" href="{{wa_confirm}}">📸 KONFIRMASI KE WA ADMIN →</a>
<a class="btn" style="background:#111;color:#fff" href="/cs">💬 Butuh Bantuan? CS Live</a>
<a class="btn" style="background:#fff;color:#111;border:1px solid #ddd" href="/">← Balik ke Toko</a>
</div>
""" + NAV + """</body></html>
"""

HTML_VOUCHER = """
<!DOCTYPE html><html><head><meta name="viewport" content="width=device-width, initial-scale=1"><title>Voucher</title>
<style>body{font-family:sans-serif;padding:14px;background:#FFF7ED;padding-bottom:80px}.v{background:#fff;border:2px dashed #F97316;padding:14px;border-radius:12px;margin-bottom:12px}.v b{font-size:18px;color:#EA580C}.btn{background:#111;color:#fff;padding:10px;display:block;text-align:center;border-radius:10px;text-decoration:none;margin-top:8px;font-weight:700}.fia{background:#FFF7ED;border-color:#111}.fia b{color:#111}</style></head><body>
<a href="/" style="color:#111;text-decoration:none">← Balik</a><h2>🎟️ Voucher Kamu</h2>
<div class="v fia"><b>🔥 FIA10 - VOUCHER FIA</b><br>Diskon 10% Khusus Diamond FF<br><a class="btn" href="/keranjang">Pakai Voucher FIA10</a></div>
<div class="v fia"><b>🔥 FIA20 - VOUCHER FIA</b><br>Diskon 20% Khusus Followers TikTok<br><a class="btn" href="/keranjang">Pakai Voucher FIA20</a></div>
<div class="v"><b>PANGERAN10</b><br>Diskon 10% Semua Produk<br><a class="btn" href="/keranjang">Pakai Voucher Ini</a></div>
<div class="v"><b>SULTAN20</b><br>Diskon 20% Khusus Akun Sultan & Diamond 500+<br><a class="btn" href="/keranjang">Pakai Voucher Ini</a></div>
<div class="v"><b>BARU5K</b><br>Potong Rp 5.000 buat pembeli baru<br><a class="btn" href="/keranjang">Pakai Voucher Ini</a></div>
""" + NAV + """</body></html>
"""

HTML_CS = """
<!DOCTYPE html><html><head><meta name="viewport" content="width=device-width, initial-scale=1"><title>CS Live</title>
<style>body{font-family:sans-serif;margin:0;background:#FFF7ED;padding-bottom:130px}.head{background:#111;color:#fff;padding:14px;display:flex;gap:10px;align-items:center}.head img{width:48px;height:48px;border-radius:50%;object-fit:cover;border:2px solid #fff}.chat{padding:12px}.msg{max-width:85%;padding:10px 12px;border-radius:14px;margin-bottom:8px;font-size:14px;line-height:1.5;display:flex;gap:8px}.msg img{width:28px;height:28px;border-radius:50%;object-fit:cover;flex-shrink:0}.bot{background:#fff;box-shadow:0 1px 4px rgba(0,0,0,.08)}.me{background:#EA580C;color:#fff;margin-left:auto}.admin{background:#DCFCE7}.quick{display:flex;gap:6px;flex-wrap:wrap;padding:10px 12px}.quick button{background:#fff;border:1px solid #F97316;color:#EA580C;padding:7px 10px;border-radius:20px;font-size:12px}.inputbar{position:fixed;bottom:60px;left:0;right:0;background:#fff;padding:10px;display:flex;gap:8px;border-top:1px solid #eee}.inputbar input{flex:1;padding:12px;border:1px solid #ddd;border-radius:20px}.inputbar button{background:#EA580C;color:#fff;border:none;padding:12px 16px;border-radius:20px;font-weight:800}</style></head><body>
<div class="head"><img src="{{cs_foto}}"><div><b>{{cs_nama}} - CS Pangeranstore</b><br><span style="font-size:11px">● {{cs_status}} • Balas Otomatis + Admin Live</span></div></div>
<div class="quick">
<button onclick="kirim('followers tiktok')">👥 Followers TikTok</button>
<button onclick="kirim('diamond ff')">💎 Diamond FF</button>
<button onclick="kirim('cara order')">🛒 Cara Order</button>
<button onclick="kirim('voucher FIA')">🎟️ Voucher FIA</button>
<button onclick="kirim('metode pembayaran')">💳 Pembayaran</button>
</div>
<div class="chat" id="chat"></div>
<div class="inputbar"><input id="inp" placeholder="Ketik pertanyaan kamu... contoh: followers tiktok apakah ada?"><button onclick="kirim()">Kirim</button></div>
""" + NAV + """
<script>
let CS_FOTO="{{cs_foto}}"; let CS_NAMA="{{cs_nama}}";
function kirim(teks){
  var inp=document.getElementById('inp'); var t=teks||inp.value; if(!t) return; inp.value='';
  fetch('/cs/kirim',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({teks:t})}).then(()=>load());
}
async function load(){
  let r=await fetch('/cs/pesan'); let d=await r.json();
  let chat=document.getElementById('chat');
  let html='<div class="msg bot"><img src="'+CS_FOTO+'"><div><b>'+CS_NAMA+':</b><br>Halo kak! 👋 Aku '+CS_NAMA+' dari pangeranstore. Aku hafal semua produk! Coba ketik: <b>"followers tiktok"</b> / <b>"diamond ff"</b> / <b>"voucher FIA"</b> / <b>"cara order"</b></div></div>';
  d.pesan.forEach(m=>{
    if(m.dari=='customer') html+='<div class="msg me"><div>'+m.teks+'</div></div>';
    else if(m.dari=='admin') html+='<div class="msg admin"><img src="'+CS_FOTO+'"><div><b>'+CS_NAMA+' (Admin):</b><br>'+m.teks+'</div></div>';
    else html+='<div class="msg bot"><img src="'+CS_FOTO+'"><div><b>'+CS_NAMA+':</b><br>'+m.teks+'</div></div>';
  });
  chat.innerHTML=html; window.scrollTo(0,document.body.scrollHeight);
}
setInterval(load, 3000); load();
document.getElementById('inp').addEventListener('keypress',function(e){ if(e.key==='Enter') kirim(); });
</script>
</body></html>
"""

@app.route("/")
def home():
    q = request.args.get("q", ""); kat = request.args.get("kat", "Semua")
    data = load_produk()
    if kat != "Semua": data = [x for x in data if x["kat"] == kat]
    if q: data = [x for x in data if q.lower() in x["nama"].lower() or q.lower() in x["kat"].lower()]
    return render_template_string(HTML_HOME, produk=data, kategori=KATEGORI, kat=kat, q=q, wa=WA_NUMBER, cart_count=sum(session.get("cart", {}).values()))

@app.route("/produk/<int:pid>")
def detail(pid):
    p = next((x for x in load_produk() if x["id"] == pid), None)
    if not p: return redirect("/")
    return render_template_string(HTML_DETAIL, p=p, cart_count=sum(session.get("cart", {}).values()))

@app.route("/tambah/<int:pid>")
def tambah(pid):
    cart = session.get("cart", {}); cart[str(pid)] = cart.get(str(pid), 0) + 1; session["cart"] = cart
    return redirect(request.referrer or "/")

@app.route("/beli-sekarang/<int:pid>")
def beli_sekarang(pid):
    session["cart"] = {str(pid): 1}; return redirect("/keranjang")

@app.route("/hapus/<int:pid>")
def hapus(pid):
    cart = session.get("cart", {}); cart.pop(str(pid), None); session["cart"] = cart
    return redirect("/keranjang")

@app.route("/keranjang")
def keranjang():
    cart = session.get("cart", {}); items = []; total = 0
    for pid, qty in cart.items():
        p = next((x for x in load_produk() if x["id"] == int(pid)), None)
        if p: items.append({"id": p["id"], "nama": p["nama"], "kat": p["kat"], "harga": p["harga"], "qty": qty}); total += p["harga"] * qty
    kode = session.get("voucher", ""); diskon = 0
    if kode in VOUCHER:
        v = VOUCHER[kode]; diskon = int(total * v) if v < 1 else v
        if diskon > total: diskon = total
    return render_template_string(HTML_CHECKOUT, items=items, total=total, diskon=diskon, kode=kode, cart_count=sum(cart.values()))

@app.route("/pakai-voucher", methods=["POST"])
def pakai():
    kode = request.form.get("kode", "").strip().upper()
    if kode in VOUCHER: session["voucher"] = kode
    else: session.pop("voucher", None)
    return redirect("/keranjang")

@app.route("/voucher")
def voucher():
    return render_template_string(HTML_VOUCHER, cart_count=sum(session.get("cart", {}).values()))

@app.route("/cs")
def cs():
    cs = load_cs()
    return render_template_string(HTML_CS, cs_foto=cs.get("foto",""), cs_nama=cs.get("nama","Pangeran"), cs_status=cs.get("status","Online"), cart_count=sum(session.get("cart", {}).values()))

@app.route("/cs/kirim", methods=["POST"])
def cs_kirim():
    data = request.get_json() or {}
    teks = data.get("teks","")[:300]
    if not teks: return jsonify({"ok": False})
    CHAT.append({"dari": "customer", "teks": teks})
    if not ADMIN_ONLINE["online"]:
        j = bot_jawab(teks)
        if j: CHAT.append({"dari": "bot", "teks": j})
        else: CHAT.append({"dari": "bot", "teks": "Hmm, pertanyaan kakak unik nih 😅 Aku udah terusin ke Admin ya! Sambil nunggu, coba ketik 'followers tiktok' / 'diamond ff' / 'voucher FIA' / 'cara order' ya!"})
    if len(CHAT) > 100: del CHAT[:50]
    return jsonify({"ok": True})

@app.route("/cs/pesan")
def cs_pesan():
    return jsonify({"pesan": CHAT, "admin_online": ADMIN_ONLINE["online"]})

@app.route("/buat-pesanan", methods=["POST"])
def buat():
    nama = request.form.get("nama"); idgame = request.form.get("idgame"); wa_user = request.form.get("wa"); bayar = request.form.get("bayar")
    cart = session.get("cart", {}); items = []; total = 0
    for pid, qty in cart.items():
        p = next((x for x in load_produk() if x["id"] == int(pid)), None)
        if p: items.append({"id": p["id"], "nama": p["nama"], "harga": p["harga"], "qty": qty}); total += p["harga"] * qty
    kode = session.get("voucher", ""); diskon = 0
    if kode in VOUCHER:
        v = VOUCHER[kode]; diskon = int(total * v) if v < 1 else v
    total_bayar = total - diskon
    order_id = f"PGN-{random.randint(1000,9999)}"
    pesan = f"Halo min! Sudah transfer untuk Order {order_id}:%0A"
    for i in items: pesan += f"- {i['nama']} x{i['qty']}%0A"
    pesan += f"Total: Rp {total_bayar:,}%0ANama: {nama}%0AID: {idgame}%0ABayar: {bayar}%0AIni bukti transfernya:"
    wa_confirm = wa_link(pesan)
    session["cart"] = {}; session.pop("voucher", None)
    return render_template_string(HTML_SUKSES, items=items, total=total_bayar, nama=nama, idgame=idgame, bayar=bayar, order_id=order_id, wa_confirm=wa_confirm, cart_count=0)

@app.route("/admin", methods=["GET", "POST"])
def admin():
    if request.method == "POST":
        if request.form.get("password") == ADMIN_PASSWORD:
            session["admin"] = True; ADMIN_ONLINE["online"] = True; return redirect("/admin")
        return "Password salah! <a href='/admin'>Coba lagi</a>"
    if not session.get("admin"):
        return '<form method="POST" style="padding:20px;font-family:sans-serif"><h2>Login Admin</h2><input name="password" type="password" placeholder="Password" style="padding:12px;width:100%;margin-bottom:10px"><button style="padding:12px;width:100%;background:#111;color:#fff;border:none;border-radius:8px">Login</button></form>'
    produk = load_produk(); cs = load_cs()
    html = "<div style='font-family:sans-serif;padding:15px;max-width:700px;margin:auto'><h2>👑 Admin - pangeranstore</h2>"
    html += f"<p>🟢 Lu ONLINE - Bot OFF, lu yang bales chat!</p>"
    html += "<a href='/admin/chat' style='display:block;background:#25D366;color:#fff;padding:14px;text-align:center;border-radius:10px;text-decoration:none;font-weight:800;margin-bottom:8px'>💬 BUKA LIVE CHAT - BALES CUSTOMER</a>"
    html += f"<a href='/admin/cs' style='display:block;background:#111;color:#fff;padding:14px;text-align:center;border-radius:10px;text-decoration:none;font-weight:800;margin-bottom:8px'>📸 GANTI FOTO CS - Foto CS sekarang: <br><img src='{cs.get('foto','')}' style='width:60px;height:60px;border-radius:50%;object-fit:cover;margin-top:6px'><br>{cs.get('nama','')} - {cs.get('status','')}</a>"
    html += "<a href='/' style='display:block;background:#fff;color:#111;border:1px solid #ddd;padding:12px;text-align:center;border-radius:10px;text-decoration:none;margin-bottom:12px'>Lihat Toko</a> | <a href='/admin/logout'>Logout</a><hr>"
    html += "<h3>📸 Ganti Foto Produk</h3>"
    for p in produk:
        html += f"<div style='border:1px solid #eee;padding:10px;border-radius:10px;margin-bottom:10px;display:flex;gap:10px'><img src='{p['img']}' style='width:80px;height:80px;object-fit:cover;border-radius:8px'>"
        html += f"<div style='flex:1'><b>{p['nama']}</b><br>Rp {p['harga']:,} • Stok {p['stok']}<br><a href='/admin/edit/{p['id']}' style='background:#F97316;color:#fff;padding:6px 12px;border-radius:8px;text-decoration:none;font-size:12px;display:inline-block;margin-top:6px'>✏️ Edit Foto / Harga</a></div></div>"
    html += "</div>"
    return html

@app.route("/admin/cs", methods=["GET", "POST"])
def admin_cs():
    if not session.get("admin"): return redirect("/admin")
    cs = load_cs()
    if request.method == "POST":
        cs["nama"] = request.form.get("nama", cs["nama"])
        cs["foto"] = request.form.get("foto", cs["foto"]) or cs["foto"]
        cs["status"] = request.form.get("status", cs["status"])
        save_cs(cs); return redirect("/admin")
    return f"""
    <div style="font-family:sans-serif;padding:16px;max-width:600px;margin:auto">
    <a href="/admin">← Balik Admin</a><h2>📸 Ganti Foto CS</h2>
    <p>Foto CS sekarang:</p><img src="{cs.get('foto','')}" style="width:120px;height:120px;border-radius:50%;object-fit:cover;border:3px solid #F97316">
    <p>Nama CS: <b>{cs.get('nama','')}</b><br>Status: {cs.get('status','')}</p>
    <form method="POST">
    <label>Nama CS (contoh: Pangeran / Bang Pangeran / Admin Pangeran)</label><input name="nama" value="{cs.get('nama','')}" style="width:100%;padding:12px;margin-bottom:8px;border:1px solid #ddd;border-radius:10px;box-sizing:border-box">
    <label>Link Foto CS (Foto Lu!)</label><input name="foto" value="{cs.get('foto','')}" style="width:100%;padding:12px;margin-bottom:8px;border:1px solid #ddd;border-radius:10px;box-sizing:border-box">
    <p style="font-size:12px;color:#888">Cara dapet link foto lu:<br>1. Buka IG / TikTok lu -> Buka foto profil lu / foto lu yang bagus -> Titik 3 -> Salin Link<br>2. Atau upload foto lu ke Google Drive / Imgur -> Salin Link Gambar<br>3. Tempel disini -> Simpan. Foto CS langsung berubah jadi foto lu!</p>
    <label>Status CS</label><input name="status" value="{cs.get('status','')}" style="width:100%;padding:12px;margin-bottom:8px;border:1px solid #ddd;border-radius:10px;box-sizing:border-box">
    <button style="width:100%;padding:14px;background:#EA580C;color:#fff;border:none;border-radius:12px;font-weight:800">💾 SIMPAN FOTO CS</button>
    </form></div>
    """

@app.route("/admin/edit/<int:pid>", methods=["GET", "POST"])
def admin_edit(pid):
    if not session.get("admin"): return redirect("/admin")
    produk = load_produk()
    p = next((x for x in produk if x["id"] == pid), None)
    if not p: return redirect("/admin")
    if request.method == "POST":
        p["nama"] = request.form.get("nama", p["nama"])
        p["harga"] = int(request.form.get("harga", p["harga"]) or p["harga"])
        p["harga_coret"] = int(request.form.get("harga_coret", p["harga_coret"]) or p["harga_coret"])
        p["stok"] = int(request.form.get("stok", p["stok"]) or p["stok"])
        p["img"] = request.form.get("img", p["img"]) or p["img"]
        p["desc"] = request.form.get("desc", p["desc"])
        p["label"] = request.form.get("label", p["label"])
        save_produk(produk); return redirect("/admin")
    return f"""
    <div style="font-family:sans-serif;padding:16px;max-width:600px;margin:auto">
    <a href="/admin">← Balik</a><h2>✏️ Edit Produk</h2><img src="{p['img']}" style="width:100%;height:220px;object-fit:cover;border-radius:12px">
    <form method="POST" style="margin-top:12px">
    <label>Nama</label><input name="nama" value="{p['nama']}" style="width:100%;padding:12px;margin-bottom:8px;border:1px solid #ddd;border-radius:10px;box-sizing:border-box">
    <label>Harga</label><input name="harga" type="number" value="{p['harga']}" style="width:100%;padding:12px;margin-bottom:8px;border:1px solid #ddd;border-radius:10px;box-sizing:border-box">
    <label>Harga Coret</label><input name="harga_coret" type="number" value="{p['harga_coret']}" style="width:100%;padding:12px;margin-bottom:8px;border:1px solid #ddd;border-radius:10px;box-sizing:border-box">
    <label>Stok</label><input name="stok" type="number" value="{p['stok']}" style="width:100%;padding:12px;margin-bottom:8px;border:1px solid #ddd;border-radius:10px;box-sizing:border-box">
    <label>Label</label><input name="label" value="{p['label']}" style="width:100%;padding:12px;margin-bottom:8px;border:1px solid #ddd;border-radius:10px;box-sizing:border-box">
    <label>Link Foto Produk</label><input name="img" value="{p['img']}" style="width:100%;padding:12px;margin-bottom:8px;border:1px solid #ddd;border-radius:10px;box-sizing:border-box">
    <label>Deskripsi</label><input name="desc" value="{p['desc']}" style="width:100%;padding:12px;margin-bottom:8px;border:1px solid #ddd;border-radius:10px;box-sizing:border-box">
    <button style="width:100%;padding:14px;background:#EA580C;color:#fff;border:none;border-radius:12px;font-weight:800">💾 SIMPAN</button>
    </form></div>
    """

@app.route("/admin/chat", methods=["GET", "POST"])
def admin_chat():
    if not session.get("admin"): return redirect("/admin")
    ADMIN_ONLINE["online"] = True
    if request.method == "POST":
        teks = request.form.get("teks","")[:500]
        if teks: CHAT.append({"dari": "admin", "teks": teks})
        return redirect("/admin/chat")
    cs = load_cs()
    html = f"<div style='font-family:sans-serif;padding:14px;max-width:600px;margin:auto'><a href='/admin'>← Balik Admin</a><h2>💬 Live Chat - Bales Customer</h2><p>Lu ONLINE, bot OFF. Bales disini!</p><div style='background:#f8f8f8;padding:12px;border-radius:12px'>"
    if not CHAT: html += "<p style='color:#888'>Belum ada chat.</p>"
    for m in CHAT:
        if m["dari"] == "customer": html += f"<div style='background:#fff;padding:10px;border-radius:10px;margin-bottom:8px'><b>👤 Customer:</b><br>{m['teks']}</div>"
        elif m["dari"] == "admin": html += f"<div style='background:#DCFCE7;padding:10px;border-radius:10px;margin-bottom:8px'><b>👑 Lu ({cs.get('nama','')}):</b><br>{m['teks']}</div>"
        else: html += f"<div style='background:#eee;padding:10px;border-radius:10px;margin-bottom:8px'><b>🤖 Bot:</b><br>{m['teks']}</div>"
    html += "</div><form method='POST' style='display:flex;gap:8px;margin-top:12px'><input name='teks' placeholder='Ketik balasan...' style='flex:1;padding:12px;border:1px solid #ddd;border-radius:20px' required><button style='background:#25D366;color:#fff;border:none;padding:12px 18px;border-radius:20px;font-weight:800'>Kirim</button></form>"
    html += "<br><a href='/admin/chat' style='display:block;text-align:center;background:#111;color:#fff;padding:12px;border-radius:10px;text-decoration:none'>🔄 Refresh</a>"
    html += "<br><a href='/admin/chat/clear' style='display:block;text-align:center;color:red;font-size:12px;margin-top:10px'>Hapus Semua Chat</a></div>"
    return html

@app.route("/admin/chat/clear")
def admin_chat_clear():
    if not session.get("admin"): return redirect("/admin")
    CHAT.clear(); return redirect("/admin/chat")

@app.route("/admin/logout")
def logout():
    session.pop("admin", None); ADMIN_ONLINE["online"] = False; return redirect("/")

if __name__ == "__main__":
    app.run()