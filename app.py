from flask import Flask, send_file, request, jsonify
import os, random, time, json, re
aplikasi = Flask(__nama__, static_folder='statis')
ADMIN_PASSWORD = "pangeran123"
DATA_FILE = "data.json"
def load_data():
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE) as f: return json.load(f)
        except: pass
    return {"products":[
        {"id":1,"n":"Followers TikTok 1000","p":25000,"img":"https://cdn-icons-png.flaticon.com/512/3046/3046121.png","terjual":1240,"cat":"TikTok","stok":"Ready","desc":"Followers TikTok asli."},
        {"id":2,"n":"Like TikTok 1000","p":15000,"img":"https://cdn-icons-png.flaticon.com/512/833/833472.png","terjual":860,"cat":"TikTok","stok":"Ready","desc":"Like TikTok."},
        {"id":3,"n":"Followers Instagram 1000","p":30000,"img":"https://cdn-icons-png.flaticon.com/512/2111/2111463.png","terjual":980,"cat":"Instagram","stok":"Ready","desc":"Followers IG."},
        {"id":4,"n":"Views TikTok 10000","p":10000,"img":"https://cdn-icons-png.flaticon.com/512/159/159604.png","terjual":2100,"cat":"Views","stok":"Ready","desc":"Views TikTok."},
        {"id":5,"n":"Followers TikTok 5000","p":110000,"img":"https://cdn-icons-png.flaticon.com/512/3046/3046121.png","terjual":540,"cat":"TikTok","stok":"Ready","desc":"Followers TikTok 5000."},
        {"id":6,"n":"Like Instagram 1000","p":18000,"img":"https://cdn-icons-png.flaticon.com/512/833/833472.png","terjual":720,"cat":"Instagram","stok":"Ready","desc":"Like IG."},
        {"id":7,"n":"Followers TikTok 10000","p":200000,"img":"https://cdn-icons-png.flaticon.com/512/3046/3046121.png","terjual":310,"cat":"TikTok","stok":"Ready","desc":"Followers TikTok 10000."},
        {"id":8,"n":"Views Instagram 5000","p":12000,"img":"https://cdn-icons-png.flaticon.com/512/159/159604.png","terjual":1500,"cat":"Views","stok":"Ready","desc":"Views IG."},
        {"id":10,"n":"Diamond Free Fire 50","p":7500,"img":"https://cdn-icons-png.flaticon.com/512/1374/1374069.png","terjual":1800,"cat":"Free Fire","stok":"Ready","desc":"Diamond FF 50."},
        {"id":11,"n":"Diamond Free Fire 70","p":9000,"img":"https://cdn-icons-png.flaticon.com/512/1374/1374069.png","terjual":850,"cat":"Free Fire","stok":"Ready","desc":"Diamond FF 70."},
        {"id":12,"n":"Diamond Free Fire 100","p":12000,"img":"https://cdn-icons-png.flaticon.com/512/1374/1374069.png","terjual":1200,"cat":"Free Fire","stok":"Ready","desc":"Diamond FF 100."},
        {"id":13,"n":"Diamond Free Fire 140","p":18000,"img":"https://cdn-icons-png.flaticon.com/512/1374/1374069.png","terjual":950,"cat":"Free Fire","stok":"Ready","desc":"Diamond FF 140 Terlaris."},
        {"id":14,"n":"Diamond Free Fire 210","p":26000,"img":"https://cdn-icons-png.flaticon.com/512/1374/1374069.png","terjual":720,"cat":"Free Fire","stok":"Ready","desc":"Diamond FF 210."},
        {"id":15,"n":"Diamond Free Fire 355","p":45000,"img":"https://cdn-icons-png.flaticon.com/512/1374/1374069.png","terjual":680,"cat":"Free Fire","stok":"Ready","desc":"Diamond FF 355."},
        {"id":16,"n":"Diamond Free Fire 500","p":65000,"img":"https://cdn-icons-png.flaticon.com/512/1374/1374069.png","terjual":320,"cat":"Free Fire","stok":"Ready","desc":"Diamond FF 500."},
        {"id":17,"n":"Diamond Free Fire 720","p":90000,"img":"https://cdn-icons-png.flaticon.com/512/1374/1374069.png","terjual":540,"cat":"Free Fire","stok":"Ready","desc":"Diamond FF 720."},
        {"id":18,"n":"Diamond Free Fire 1000","p":120000,"img":"https://cdn-icons-png.flaticon.com/512/1374/1374069.png","terjual":210,"cat":"Free Fire","stok":"Ready","desc":"Diamond FF 1000."},
        {"id":19,"n":"Diamond Free Fire 2000","p":230000,"img":"https://cdn-icons-png.flaticon.com/512/1374/1374069.png","terjual":210,"cat":"Free Fire","stok":"Ready","desc":"Diamond FF 2000."},
        {"id":20,"n":"Membership Free Fire Mingguan","p":28000,"img":"https://cdn-icons-png.flaticon.com/512/1374/1374069.png","terjual":420,"cat":"Free Fire","stok":"Ready","desc":"Membership Mingguan."},
        {"id":21,"n":"Membership Free Fire Bulanan","p":85000,"img":"https://cdn-icons-png.flaticon.com/512/1374/1374069.png","terjual":310,"cat":"Free Fire","stok":"Ready","desc":"Membership Bulanan."},
        {"id":23,"n":"Diamond Mobile Legends 50","p":14000,"img":"https://cdn-icons-png.flaticon.com/512/1374/1374069.png","terjual":1500,"cat":"Mobile Legends","stok":"Ready","desc":"Diamond ML 50."},
        {"id":24,"n":"Diamond Mobile Legends 100","p":28000,"img":"https://cdn-icons-png.flaticon.com/512/1374/1374069.png","terjual":2100,"cat":"Mobile Legends","stok":"Ready","desc":"Diamond ML 100."},
        {"id":25,"n":"Diamond Mobile Legends 250","p":68000,"img":"https://cdn-icons-png.flaticon.com/512/1374/1374069.png","terjual":980,"cat":"Mobile Legends","stok":"Ready","desc":"Diamond ML 250."},
        {"id":26,"n":"Diamond Mobile Legends 500","p":135000,"img":"https://cdn-icons-png.flaticon.com/512/1374/1374069.png","terjual":750,"cat":"Mobile Legends","stok":"Ready","desc":"Diamond ML 500."},
        {"id":27,"n":"Diamond Mobile Legends 1000","p":265000,"img":"https://cdn-icons-png.flaticon.com/512/1374/1374069.png","terjual":320,"cat":"Mobile Legends","stok":"Ready","desc":"Diamond ML 1000."},
        {"id":28,"n":"Weekly Diamond Pass ML","p":28000,"img":"https://cdn-icons-png.flaticon.com/512/1374/1374069.png","terjual":890,"cat":"Mobile Legends","stok":"Ready","desc":"Weekly Pass ML."},
        {"id":29,"n":"Starlight Member ML","p":140000,"img":"https://cdn-icons-png.flaticon.com/512/1374/1374069.png","terjual":410,"cat":"Mobile Legends","stok":"Ready","desc":"Starlight ML."},
        {"id":30,"n":"UC PUBG 60","p":14000,"img":"https://cdn-icons-png.flaticon.com/512/1374/1374069.png","terjual":1100,"cat":"PUBG","stok":"Ready","desc":"UC PUBG 60."},
        {"id":31,"n":"UC PUBG 100","p":25000,"img":"https://cdn-icons-png.flaticon.com/512/1374/1374069.png","terjual":900,"cat":"PUBG","stok":"Ready","desc":"UC PUBG 100."},
        {"id":32,"n":"UC PUBG 325","p":75000,"img":"https://cdn-icons-png.flaticon.com/512/1374/1374069.png","terjual":620,"cat":"PUBG","stok":"Ready","desc":"UC PUBG 325."},
        {"id":33,"n":"UC PUBG 500","p":120000,"img":"https://cdn-icons-png.flaticon.com/512/1374/1374069.png","terjual":480,"cat":"PUBG","stok":"Ready","desc":"UC PUBG 500."},
        {"id":34,"n":"UC PUBG 1000","p":230000,"img":"https://cdn-icons-png.flaticon.com/512/1374/1374069.png","terjual":210,"cat":"PUBG","stok":"Ready","desc":"UC PUBG 1000."},
        {"id":35,"n":"Robux 80","p":15000,"img":"https://cdn-icons-png.flaticon.com/512/1374/1374069.png","terjual":980,"cat":"Roblox","stok":"Ready","desc":"Robux 80."},
        {"id":36,"n":"Robux 400","p":70000,"img":"https://cdn-icons-png.flaticon.com/512/1374/1374069.png","terjual":730,"cat":"Roblox","stok":"Ready","desc":"Robux 400."},
        {"id":37,"n":"Robux 800","p":135000,"img":"https://cdn-icons-png.flaticon.com/512/1374/1374069.png","terjual":520,"cat":"Roblox","stok":"Ready","desc":"Robux 800."},
        {"id":38,"n":"Robux 1700","p":260000,"img":"https://cdn-icons-png.flaticon.com/512/1374/1374069.png","terjual":280,"cat":"Roblox","stok":"Ready","desc":"Robux 1700."},
        {"id":39,"n":"Genesis Crystal Genshin 60","p":15000,"img":"https://cdn-icons-png.flaticon.com/512/1374/1374069.png","terjual":860,"cat":"Genshin","stok":"Ready","desc":"Genesis 60."},
        {"id":40,"n":"Genesis Crystal Genshin 300","p":70000,"img":"https://cdn-icons-png.flaticon.com/512/1374/1374069.png","terjual":450,"cat":"Genshin","stok":"Ready","desc":"Genesis 300."},
        {"id":41,"n":"Valorant Points 100","p":14000,"img":"https://cdn-icons-png.flaticon.com/512/1374/1374069.png","terjual":760,"cat":"Valorant","stok":"Ready","desc":"VP 100."},
        {"id":42,"n":"Valorant Points 500","p":68000,"img":"https://cdn-icons-png.flaticon.com/512/1374/1374069.png","terjual":410,"cat":"Valorant","stok":"Ready","desc":"VP 500."},
        {"id":43,"n":"Honor of Kings Tokens 100","p":15000,"img":"https://cdn-icons-png.flaticon.com/512/1374/1374069.png","terjual":620,"cat":"Honor of Kings","stok":"Ready","desc":"Tokens HOK 100."},
        {"id":50,"n":"Akun Free Fire Sultan","p":250000,"img":"https://cdn-icons-png.flaticon.com/512/1374/1374069.png","terjual":45,"cat":"Akun Game","stok":"Ready","desc":"Akun FF Sultan."},
        {"id":51,"n":"Akun Free Fire Sultan Evo Max","p":450000,"img":"https://cdn-icons-png.flaticon.com/512/1374/1374069.png","terjual":28,"cat":"Akun Game","stok":"Ready","desc":"Akun FF Evo Max."},
        {"id":52,"n":"Akun Free Fire Sultan Bundle Langka","p":250000,"img":"https://cdn-icons-png.flaticon.com/512/1374/1374069.png","terjual":32,"cat":"Akun Game","stok":"Ready","desc":"Akun FF Bundle Langka."},
        {"id":53,"n":"Akun Free Fire Semi Sultan","p":150000,"img":"https://cdn-icons-png.flaticon.com/512/1374/1374069.png","terjual":67,"cat":"Akun Game","stok":"Ready","desc":"Akun FF Semi Sultan."},
        {"id":54,"n":"Akun Free Fire Pemula","p":75000,"img":"https://cdn-icons-png.flaticon.com/512/1374/1374069.png","terjual":88,"cat":"Akun Game","stok":"Ready","desc":"Akun FF Pemula."},
        {"id":55,"n":"Akun Free Fire Bot / Murah","p":35000,"img":"https://cdn-icons-png.flaticon.com/512/1374/1374069.png","terjual":150,"cat":"Akun Game","stok":"Ready","desc":"Akun FF Bot."},
        {"id":56,"n":"Akun Free Fire Sultan + Full Skin Senjata","p":350000,"img":"https://cdn-icons-png.flaticon.com/512/1374/1374069.png","terjual":19,"cat":"Akun Game","stok":"Ready","desc":"Akun FF Full Skin."},
        {"id":57,"n":"Akun Free Fire Level 70+ Pro","p":550000,"img":"https://cdn-icons-png.flaticon.com/512/1374/1374069.png","terjual":12,"cat":"Akun Game","stok":"Ready","desc":"Akun FF Level 70+."},
        {"id":58,"n":"Akun Free Fire Old Season 1","p":800000,"img":"https://cdn-icons-png.flaticon.com/512/1374/1374069.png","terjual":8,"cat":"Akun Game","stok":"Ready","desc":"Akun FF Old Season 1."},
        {"id":59,"n":"Akun Mobile Legends Sultan","p":300000,"img":"https://cdn-icons-png.flaticon.com/512/1374/1374069.png","terjual":22,"cat":"Akun Game","stok":"Ready","desc":"Akun ML Sultan."},
        {"id":60,"n":"Akun PUBG Sultan","p":280000,"img":"https://cdn-icons-png.flaticon.com/512/1374/1374069.png","terjual":15,"cat":"Akun Game","stok":"Ready","desc":"Akun PUBG Sultan."},
    ],"orders":{},"chats":{}}
def save_data():
        with open(DATA_FILE,"w") as f:
                json.dump(DB, f, indent=2)
PRODUCTS = DB["products"]; ORDERS = DB["orders"]; CHATS = DB.get("chats",{})
def save(): DB["products"]=PRODUCTS; save_data()
def cari_produk(t):
    t=t.lower(); hasil=[]
    for p in PRODUCTS:
        nama=p["n"].lower()
        alias={"ff":"free fire","ml":"mobile legends","mlbb":"mobile legends","uc":"pubg","dm":"diamond","dimond":"diamond","diamon":"diamond","foll":"followers","flw":"followers","tt":"tiktok","ig":"instagram","valo":"valorant","hok":"honor","robux":"roblox","sultan":"sultan","evo":"evo","akun":"akun"}
        score=0
        for kata in t.split():
            k=alias.get(kata,kata)
            if k in nama: score+=2
            for w in nama.split():
                if len(k)>3 and (k in w or w in k): score+=1
        for num in re.findall(r'\d+',t):
            if num in nama: score+=3
        if score>=2: hasil.append((score,p))
    hasil.sort(key=lambda x:-x[0]); return [p for s,p in hasil[:3]]
def bot_reply(text, user):
    t=text.lower().strip()
    m=re.search(r'bh[-\s]?(\d+)',t)
    if m:
        oid="BH-"+m.group(1)
        if oid in ORDERS:
            o=ORDERS[oid]; return f"✅ Ketemu! No Order {oid}\nStatus: {o['status']}\nProduk: {', '.join([x['n'] for x in o['items']])}\nBayar: Rp {(o.get('totalBayar') or o.get('total',0)):,} via {o.get('metodeBayar','-')}\nTarget: {o.get('alamat')}\n\nMau saya hubungkan ke Admin? Ketik 'hubungkan admin' ya!"
        return f"No Order {oid} belum ketemu. Cek lagi ya, mungkin salah ketik? Atau ketik 'hubungkan admin' biar Admin cek langsung!"
    if any(k in t for k in ["hubungkan","admin","manusia","orang","cs asli","chat admin","mau admin","panggil admin","operator","orang asli","pangeran","balesin","tolong admin","mau ngomong","mau bicara","mau tanya admin"]):
        return "Oke! Saya hubungkan kamu ke Admin Pangeran sekarang ya... ⏳ Admin sudah dapat notif! Tunggu sebentar, Admin akan balas di sini. Kalau urgent, langsung WA Admin: 089681720573 (WA asli, BUKAN nomor bayar!)"
    if any(k in t for k in ["ini toko apa","toko apa","toko ini apa","ini toko","jual apa","jualan apa","toko jual apa","ini jualan apa","store apa","apa ini","ini apa","ini web apa","web apa"]):
        return "Ini Pangeran Store kak! 👋\n\nToko Top Up Game & Sosmed Resmi & Terpercaya!\n\nKita jual:\n💎 Diamond Game - FF, ML, PUBG, Roblox, Genshin, Valorant\n👑 Akun Game - Akun FF Sultan, Evo Max, Old Season 1, Akun ML, Akun PUBG\n🚀 Sosmed - Followers, Like, Views TikTok & Instagram\n\n⭐ Rating 4.9/5.0 - 2.300+ Penjualan - Garansi Uang Kembali!\n💬 CS Fast Respon - WA: 089681720573\n\nMau cari apa kak? Ketik aja, contoh: 'diamond ff 140' / 'akun sultan' / 'followers tiktok'!"
    if any(k in t for k in ["siapa pemilik","pemilik","owner","yang punya","punya siapa","siapa pangeran","yang jual siapa"]):
        return "Toko ini milik Pangeran kak! 👑\n\nPangeran Store - Toko Resmi sejak 2024, sudah 2.300+ transaksi berhasil!\n\nKalau mau ngomong langsung sama Pangeran, ketik 'hubungkan admin' ya! Atau WA: 089681720573!"
    if any(k in t for k in ["lokasi","dimana","di mana","alamat toko","daerah mana","kota mana","tinggal dimana","domisili"]):
        return "Kita toko online kak, base di Jakarta! 📍\n\nSemua order diproses online 24 jam, gak perlu datang ke toko!\nDiamond masuk 1-15 menit, Akun FF dikirim via WA max 1x24 jam!\n\nKalau mau tanya-tanya, WA aja: 089681720573!"
    if any(k in t for k in ["buka jam","buka sampai","jam berapa","tutup jam","buka kapan","24 jam","jam buka","jam tutup"]):
        return "Kita buka 24 JAM kak! 🔥\n\n• Diamond / Sosmed: Proses otomatis 24 jam, gak pernah tutup!\n• Akun FF: Diproses 09:00 - 21:00 WIB, kalau order malem dikirim besok pagi!\n• CS Bot: Online 24 jam, ngerti apapun yang kamu ketik!\n• Admin Asli: 09:00 - 21:00 WIB - WA: 089681720573!"
    if any(k in t for k in ["kenapa harus beli","kenapa beli disini","kenapa disini","kelebihan","bedanya apa","keunggulan","kenapa pangeran","kenapa pilih"]):
        return "Kenapa harus beli di Pangeran Store? 🤔\n\n✅ Proses Kilat - Diamond 1-10 menit, Akun FF max 1x24 jam\n✅ 100% Resmi & Aman - Garansi Uang Kembali!\n✅ Harga Termurah - Bisa pake voucher pangeran 20% / FIA 30%!\n✅ CS Fast Respon 24 Jam - WA: 089681720573\n✅ 2.300+ Penjualan, Rating 4.9/5.0 - Banyak testimoni asli!\n✅ Akun FF Full Data Aman + Garansi 14 Hari\n✅ Sosmed Garansi Refill 30 Hari\n\nUdah terbukti, bukan toko abal-abal! Mau order apa kak?"
    if any(k in t for k in ["percaya","aman","aman gak","aman kah","bisa dipercaya","asli","ori","legal","resmi","penipu","scam","bohong","tipu","takut","ragu","beneran","real"]):
        return "Aman 100% kak! ✅\n\n• Toko Resmi, Rating 4.9/5.0, 2.300+ Penjualan\n• Garansi Uang Kembali Jika Produk Tidak Masuk!\n• Akun FF Full Data Aman + Garansi 14 Hari\n• Sosmed Garansi Refill 30 Hari\n• Diamond Resmi & Legal, Anti Banned\n\nKalau masih ragu, cek testimoni di Home kita, atau ketik 'hubungkan admin' biar ngomong langsung sama Pangeran!"
    if any(k in t for k in ["garansi","jaminan","claim garansi","klaim garansi","garansi berapa","ada garansi"]):
        return "Ada garansi kak! 🛡️\n\n• Diamond / UC / Robux: Garansi Uang Kembali Jika Tidak Masuk!\n• Akun FF: Garansi 14 Hari - Kalau akun bermasalah, ganti akun baru / refund!\n• Followers / Like / Views: Garansi Refill 30 Hari - Kalau turun, isi ulang GRATIS!\n\nCara klaim: Kirim No Order BH-xxxxx + bukti, ketik 'hubungkan admin' biar Admin proses!"
    if any(k in t for k in ["testimoni","testi","review","bukti","ulasan","rating","penilaian","orang beli"]):
        return "Testimoni kita banyak banget kak! ⭐\n\n⭐ 4.9/5.0 - 2.300+ Penjualan!\n\n💬 'Diamond FF masuk 5 menit, asli cepet banget!' - Andi, Jakarta\n💬 'Akun FF Sultan asli, fotonya sesuai 100%!' - Raka, Bandung\n💬 'CS fast respon, nanya jam 2 pagi dibales!' - FIA, Surabaya\n\nMau jadi testimoni berikutnya? Order sekarang, pake voucher pangeran / FIA biar makin murah!"
    if any(k in t for k in ["cara order","cara beli","cara pesan","cara checkout","gimana order","gimana beli","cara beli gimana","cara order gimana","cara pesen","langkah beli","tutorial beli"]):
        return "Cara order gampang banget kak! 📦\n\n1. Pilih produk di Home, contoh: Diamond FF 140\n2. Pencet produknya buat liat detail + foto asli\n3. Pencet BELI SEKARANG / Keranjang\n4. Masukkan ID / Username Target + No WA\n5. Pilih bayar DANA / GOPAY / SEABANK\n6. Transfer + Upload Bukti Bayar\n7. Diamond masuk 1-15 menit / Akun FF dikirim max 1x24 jam!\n\nMau order apa sekarang? Ketik nama produknya, contoh: 'diamond ff 140'!"
    if any(k in t for k in ["cara bayar","bayar gimana","bayar pake","pembayaran gimana","cara pembayaran","cara tf","cara transfer","bayar dimana"]):
        return "Cara bayar gampang kak! 💳\n\n1. Pilih produk -> BELI\n2. Pilih DANA / GOPAY / SEABANK\n3. Pencet Salin Nomor\n4. Transfer sesuai nominal\n5. Upload Bukti Bayar di Checkout\n6. Beres! Langsung diproses!\n\n💜 DANA: 0895341345935\n💚 GOPAY: 0895341345935\n🧡 SEABANK: 901558398761 a.n Pangeran\n\nINGAT! WA Admin beda: 089681720573!"
    if any(k in t for k in ["cara klaim","cara pake voucher","cara pakai voucher","cara voucher","klaim voucher gimana","voucher gimana","pake voucher"]):
        return "Cara klaim voucher gampang kak! 🎟️\n\n1. Login dulu\n2. Pencet 🎟️ Voucher di Home\n3. Pencet Klaim di voucher pangeran (20%) / FIA (30%)\n4. Pilih produk -> BELI -> Checkout\n5. Masukkan kode pangeran / FIA di kolom voucher\n6. Pencet Gunakan Voucher -> Harga langsung potong!\n\nUdah klaim belum? Kalau belum, login dulu ya!"
    if any(k in t for k in ["cara lacak","cara cek","cara liat pesanan","cara track","lacak gimana","cek pesanan gimana","liat pesanan"]):
        return "Cara lacak gampang kak! 🔍\n\n1. Pencet 🔍 Lacak di Home\n2. Masukkan No Order BH-xxxxx\n3. Pencet Lacak Sekarang -> Status langsung muncul!\n\nAtau kirim aja No Order BH-xxxxx di sini, saya cek sekarang! Contoh: BH-12345!"
    if any(k in t for k in ["cara ganti","cara ubah","cara edit","ganti password","lupa password","ganti email","ganti akun"]):
        return "Kalau akun game (FF/ML) yang dibeli, bisa ganti Email & Password sendiri kak, full data aman!\n\nKalau akun login Pangeran Store lupa password, logout aja terus login lagi pake username baru, atau ketik 'hubungkan admin' biar Admin bantu reset!"
    if any(k in t for k in ["bayar","pembayaran","dana","gopay","seabank","transfer","qris","tf","bayarnya","bukti","upload bukti","udah bayar","sudah bayar","udah tf"]):
        if any(k in t for k in ["udah bayar","sudah bayar","udah tf","udah transfer"]):
            return "Udah bayar? Mantap! 🔥\n\nKirim No Order BH-xxxxx + upload bukti bayar di Checkout ya, biar Admin langsung proses!\n\nKalau udah upload bukti tapi belum masuk juga, kirim BH-xxxxx di sini, saya cek! Atau ketik 'hubungkan admin'!"
        if any(k in t for k in ["bukti","upload"]):
            return "Upload bukti gampang kak! 📸\n\nDi halaman Checkout, ada kolom Upload Bukti Bayar, pencet itu, pilih foto bukti transfer dari album HP lu, otomatis ke-upload!\n\nKalau udah upload, Admin langsung proses! Diamond 1-15 menit, Akun FF max 1x24 jam!"
        return "Bayar gampang kak! 💳\n\n💜 DANA: 0895341345935\n💚 GOPAY: 0895341345935\n🧡 SEABANK: 901558398761 a.n Pangeran\n\nINGAT! BEDA sama WA! WA Admin: 089681720573\n\nCara: Pilih produk -> BELI -> Pilih DANA/GOPAY/SEABANK -> Salin Nomor -> Transfer -> Upload Bukti -> Beres!"
    if any(k in t for k in ["kapan","lama","masuk","belum masuk","kok belum","proses","estimasi","lacak","status","pesanan","order saya","cek order","udah dikirim","kapan dikirim","mana pesanan","pesanan mana","order mana","belum datang","belum nyampe"]):
        return "Semua READY STOK kak! 🔥\n\n• Diamond FF / ML / PUBG: Masuk 1-15 menit setelah bayar!\n• Followers / Like / Views: Mulai 1-30 menit, masuk bertahap!\n• Akun FF: Data login dikirim max 1x24 jam setelah bayar!\n\nKalau >1 jam belum masuk, kirim No Order BH-xxxxx, saya cek sekarang! Atau ketik 'hubungkan admin'!"
    if any(k in t for k in ["voucher","diskon","promo","kode","fia","potongan","murah","gratis","free","cashback"]):
        if any(k in t for k in ["gratis","free"]):
            return "Gratis? Kita ada voucher diskon kak, bukan gratis! 😅\n\n🎟️ pangeran = Diskon 20%\n🎟️ FIA = Diskon 30%\n\nItu udah paling murah! Contoh: Diamond FF 140 dari Rp 18.000 jadi Rp 13.500, pake FIA jadi Rp 12.600!\n\nMau klaim? Login -> Klaim Voucher -> Pilih produk -> Masukkan kode!"
        return "Ada 2 voucher! 🎟️\n\n• pangeran = Diskon 20% Semua Produk\n• FIA = Diskon 30% Semua Produk\n\nCara: Login -> Klaim Voucher -> Pilih produk -> Masukkan kode di Checkout -> Harga langsung potong!\n\nMau saya kasih tau harga setelah diskon? Ketik nama produknya, contoh: 'diamond ff 140'!"
    if any(k in t for k in ["harga","berapa","brp","duit","murah","mahal","beli","order","jual","katalog","produk","ada","ready","stok","cari","pengen","mau","list"]) or cari_produk(t):
        produk=cari_produk(t)
        if produk:
            teks="Nih yang kamu cari! 🔥\n\n"
            for p in produk: teks+=f"✅ {p['n']}\nHarga: Rp {int(p['p']*0.75):,} (Normal Rp {p['p']:,}) -25%\nTerjual {p['terjual']} | {p['stok']} | ⭐ 4.9\nPencet produknya di Home buat liat detail + foto asli!\n\n"
            teks+="Mau order yang mana? Tinggal pencet BELI!\nBisa pake voucher pangeran 20% / FIA 30%!\nAtau ketik 'bayar' buat cara bayar!"; return teks
        return "Mau tanya harga yang mana kak? 🔥\n\nBest seller:\n• Diamond FF 140 = Rp 13.500\n• Diamond FF 500 = Rp 48.750\n• Akun FF Sultan = Rp 187.500\n• Akun FF Evo Max = Rp 337.500\n• Diamond ML 100 = Rp 21.000\n• Followers TikTok 1000 = Rp 18.750\n\nKetik aja nama produknya, contoh: 'diamond ff 140 berapa?' / 'akun sultan' / 'followers tiktok'!"
    if any(k in t for k in ["akun","sultan","evo","bundle","old","season","pemula","bot","full data","data aman","ganti email"]):
        produk=cari_produk(t)
        if produk:
            teks="👑 AKUN yang kamu cari:\n\n"
            for p in produk: teks+=f"✅ {p['n']} - Rp {int(p['p']*0.75):,} - Terjual {p['terjual']}\n"
            teks+="\nSemua full data aman + garansi! Pencet produknya buat liat foto asli + deskripsi lengkap! Atau ketik 'hubungkan admin' buat tanya detail akun!"; return teks
        return "👑 AKUN FF kita:\n• Bot = Rp 26.250\n• Pemula = Rp 56.250\n• Semi Sultan = Rp 112.500\n• Sultan = Rp 187.500\n• Sultan Evo Max = Rp 337.500\n• Old Season 1 = Rp 600.000\n\nSemua full data aman + garansi! Bisa ganti Email, Password & No HP sendiri!\n\nMau liat fotonya? Pencet produknya di tab 👤 Akun Game! Atau ketik nama akunnya, contoh: 'akun evo max'!"
    if any(k in t for k in ["followers","foll","flw","like","views","tiktok","tt","instagram","ig","private","gembok","username salah","turun","refill","naik"]):
        if any(k in t for k in ["private","gembok","kunci"]):
            return "Akun harus TIDAK private ya kak! 🔓\n\nKalau akun lu private / gembok, followers / like / views GAK BISA masuk! Buka dulu gemboknya, baru order!\n\nKalau udah dibuka tapi belum masuk, kirim username + BH-xxxxx, saya cek! Atau ketik 'hubungkan admin'!"
        if any(k in t for k in ["turun","berkurang","hilang","drop"]):
            return "Followers turun? Tenang, ada garansi refill 30 hari kak! 🔄\n\nKirim username + No Order BH-xxxxx, kita isi ulang GRATIS sampai balik lagi!\n\nKetik 'hubungkan admin' biar Admin langsung refill!"
        if any(k in t for k in ["username salah","salah username","salah link","salah id"]):
            return "Salah username? 😢\n\nKalau salah username / link, pesanan bisa gagal & tidak refund, karena udah diproses ke username yang salah.\n\nSolusi: Ketik 'hubungkan admin' + kirim username yang bener + BH-xxxxx, Admin coba bantu cek, kalau belum diproses bisa dibatalin!"
        produk=cari_produk(t)
        if produk:
            teks="🚀 SOSMED yang kamu cari:\n\n"
            for p in produk: teks+=f"✅ {p['n']} - Rp {int(p['p']*0.75):,} - Terjual {p['terjual']}\n"
            teks+="\nSemua asli & aktif + garansi refill 30 hari! Tanpa password, cukup username / link!\nPastikan akun TIDAK private!"; return teks
        return "🚀 SOSMED kita:\n• Followers TikTok 1000 = Rp 18.750\n• Like TikTok 1000 = Rp 11.250\n• Views TikTok 10000 = Rp 7.500\n• Followers IG 1000 = Rp 22.500\n\nSemua asli & aktif, garansi refill 30 hari, tanpa password!\n\nMau order yang mana? Ketik nama produknya!"
    if any(k in t for k in ["free fire","ff","diamond","dm","ml","mobile legends","mlbb","pubg","uc","robux","roblox","genshin","valorant","vp","honor","hok","crystal","token"]):
        produk=cari_produk(t)
        if produk:
            teks="💎 DIAMOND yang kamu cari:\n\n"
            for p in produk: teks+=f"✅ {p['n']} - Rp {int(p['p']*0.75):,} - Terjual {p['terjual']}\n"
            teks+="\nMau order? Pencet produknya di Home, masukkan ID yang benar, bayar, diamond masuk 1-15 menit!"; return teks
        return "💎 DIAMOND kita:\n• FF 140 = Rp 13.500\n• FF 500 = Rp 48.750\n• ML 100 = Rp 21.000\n• ML 500 = Rp 101.250\n• PUBG 325 = Rp 56.250\n• Robux 400 = Rp 52.500\n\nKetik nama produknya yang spesifik ya, contoh: 'diamond ff 140' / 'diamond ml 100' / 'uc pubg 325'!"
    if any(k in t for k in ["refund","gagal","tidak masuk","salah","komplain","kecewa","batal","penipu","scam","bohong","tipu","gak masuk","nggak masuk","belum","error","hack","ke hack","di hack","kebobolan","ketipu"]):
        if any(k in t for k in ["salah id","salah username","salah link","salah nomor"]):
            return "Salah ID? 😢\n\nKalau salah ID / username, pesanan bisa gagal & tidak refund, karena udah diproses ke ID yang salah.\n\nTapi tenang, ketik 'hubungkan admin' + kirim BH-xxxxx + ID yang bener, Admin coba cek, kalau belum diproses masih bisa dibatalin / dialihin!"
        if any(k in t for k in ["hack","ke hack","di hack"]):
            return "Akun ke hack? 😢\n\nTenang, akun FF kita garansi 14 hari! Kirim BH-xxxxx + bukti, Admin ganti akun baru / refund!\n\nPenting: Setelah terima akun, langsung ganti Email, Password & No HP ya, biar aman 100%!\n\nKetik 'hubungkan admin' biar Admin langsung tangani!"
        return "Maaf banget ya kak 🙏 Garansi kita jalan kok!\n\nKirim No Order BH-xxxxx + bukti bayar, saya cek sekarang. Atau ketik 'hubungkan admin' biar Admin langsung tangani & refund / ganti produk baru!\n\nKita toko resmi, rating 4.9, 2.300+ transaksi berhasil. Tenang aja, pasti dibantu sampai beres!"
    if any(k in t for k in ["login","daftar","register","akun saya","masuk","logout","keluar","buat akun"]):
        return "Login gampang kak! 🔐\n\n1. Pencet LOGIN / DAFTAR di atas\n2. Masukkan Username + Password (bebas, buat baru aja)\n3. Pencet Masuk -> Beres, langsung bisa klaim voucher + order!\n\nKalau lupa password, logout aja terus login lagi pake username baru, atau ketik 'hubungkan admin'!"
    if any(k in t for k in ["halo","hai","hello","hi","selamat","pagi","siang","malam","assalam","hallo","hey","woy","min","kak","bang","bro","sis","gan"]):
        return "Halo kak! Selamat datang di Pangeran Store! 👋 Saya CS Bot Pintar!\n\nSaya ngerti apapun yang kamu ketik! Coba:\n• 'ini toko apa?'\n• 'diamond ff 140 berapa?'\n• 'akun sultan yang bagus'\n• 'cara bayar gimana?'\n• 'BH-12345' buat lacak order\n• 'hubungkan admin' buat Admin asli\n\nMau tanya apa?"
    if any(k in t for k in ["terima kasih","makasih","thanks","mantap","oke","siap","thx","bagus","keren","love","suka"]):
        return "Sama-sama kak! 😊 Seneng banget bisa bantu!\n\nJangan lupa klaim voucher pangeran / FIA biar makin murah! Kalau ada apa-apa, chat aja atau ketik 'hubungkan admin' ya!"
    if any(k in t for k in ["marah","kesel","bodo","jelek","lemot","lama","ngeselin","benci","gak jelas"]):
        return "Maaf banget ya kak kalau bikin kesel 🙏\n\nSaya CS Bot, saya coba bantu sebisa saya. Kalau mau yang lebih paham, ketik 'hubungkan admin' biar Admin Pangeran langsung yang balesin kamu, dijamin fast respon!\n\nCeritain aja masalahnya apa, saya bantu!"
    if any(k in t for k in ["haha","wkwk","lol","hehe","lucu","becanda","jokes","canda"]):
        return "Wkwkwk 😂 Bisa aja kak!\n\nMau bercanda sambil order? Gas! Diamond FF 140 lagi diskon 25% nih, Rp 13.500 aja!\n\nMau order apa? Ketik aja nama produknya!"
    if any(k in t for k in ["capek","sedih","galau","pusing","stress","bosan","bete"]):
        return "Semangat ya kak! 😊 Capek main game? Top up dulu biar semangat lagi!\n\nDiamond FF 140 cuma Rp 13.500, pake voucher FIA jadi Rp 12.600!\n\nMau top up apa? Ketik aja, saya bantu!"
    if any(k in t for k in ["cara","gimana","bagaimana","kenapa","apa","apakah","bisa","boleh","kapan","dimana","siapa","aman","percaya","asli","ori","legal","resmi"]):
        return f"Oke, saya paham kamu nanya soal '{text}'.\n\nJawaban cepat:\n• Semua produk 100% Resmi, Aman, Legal, Garansi Uang Kembali!\n• Diamond masuk 1-15 menit, Akun FF max 1x24 jam\n• Bayar ke DANA/GOPAY 0895341345935 / SEABANK 901558398761\n• WA Admin: 089681720573\n\nKetik lebih spesifik ya, contoh: 'diamond ff 140 berapa?' / 'cara bayar' / 'akun sultan' / 'BH-12345' / 'ini toko apa?' - Atau ketik 'hubungkan admin'!"
    return f"Oke kak, saya paham kamu nanya '{text}'.\n\nSaya CS Bot Pintar, saya coba bantu ya! Kamu bisa:\n1) Ketik 'ini toko apa?' - Kenalan toko\n2) Ketik nama produk + 'berapa?' - Contoh: 'diamond ff 140 berapa?'\n3) Ketik 'cara bayar' / 'cara order' / 'cara klaim voucher'\n4) Ketik 'akun' - Akun FF\n5) Kirim No Order BH-xxxxx - Lacak pesanan\n6) Ketik 'hubungkan admin' - Admin Pangeran langsung!\n\nMau yang mana? Ketik aja bebas, saya ngerti kok!"
@app.route("/")
def home():
    return """<!DOCTYPE html>
<html lang="id"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,maximum-scale=1"><title>Pangeran Store</title>
<style>
*{box-sizing:border-box;margin:0;padding:0;font-family:Arial,sans-serif}body{background:#f5f5f5;color:#222;padding-bottom:72px}
.topbar{background:#ee4d2d;color:#fff;padding:10px 12px;display:flex;justify-content:space-between;align-items:center;position:sticky;top:0;z-index:60}.logo{font-size:22px;font-weight:900;cursor:pointer}.logo small{font-size:10px;font-weight:400;display:block}.topicons{font-size:22px;display:flex;gap:12px}.cartcount{position:absolute;top:-6px;right:-6px;background:#fff;color:#ee4d2d;font-size:10px;min-width:16px;height:16px;border-radius:999px;display:flex;align-items:center;justify-content:center;font-weight:900;padding:0 3px}
.wabar{background:#25D366;color:#fff;margin:10px 12px;padding:10px 12px;border-radius:10px;font-weight:800;font-size:13px}
.search{display:flex;margin:0 12px;background:#fff;border-radius:10px;padding:8px;gap:8px;align-items:center}.search input{flex:1;border:0;outline:none;font-size:14px}.search span{font-size:18px}
.banner{margin:10px 12px;background:linear-gradient(90deg,#ee4d2d,#ff6a00);color:#fff;border-radius:14px;padding:16px;display:flex;justify-content:space-between;align-items:center}.banner h2{font-size:28px;line-height:1}.banner button{background:#ffb800;color:#fff;border:2px dashed #fff;padding:10px 14px;border-radius:10px;font-weight:900;font-size:13px}
.catrow{display:flex;gap:8px;padding:0 12px;overflow-x:auto}.catrow button{flex:1;min-width:78px;background:#fff;border:1px solid #eee;border-radius:12px;padding:12px 6px;font-weight:800;font-size:12px;cursor:pointer}
.tabrow{display:flex;gap:8px;padding:10px 12px;background:#fff;margin-top:10px}.tabrow button{flex:1;padding:12px;border:1px solid #ddd;border-radius:12px;font-weight:900;background:#fff;cursor:pointer}.tabrow button.active{background:#ee4d2d;color:#fff;border-color:#ee4d2d}
.navmenu{display:flex;gap:6px;overflow-x:auto;padding:8px 12px;background:#fff;white-space:nowrap}.navmenu span{font-size:12px;font-weight:800;padding:7px 12px;border-radius:999px;background:#f0f0f0;cursor:pointer;flex-shrink:0}.navmenu span.active{background:#ee4d2d;color:#fff}
.section{padding:14px 12px 6px;display:flex;justify-content:space-between;align-items:center}.section h2{font-size:16px}
.grid{padding:0 12px;display:grid;grid-template-columns:1fr 1fr;gap:10px}
.card{background:#fff;border-radius:12px;overflow:hidden;border:1px solid #eee;padding-bottom:10px;position:relative}.card .imgwrap{position:relative}.card img{width:100%;height:150px;object-fit:cover;cursor:pointer;background:#f5f5f5}.badge-resmi{position:absolute;top:8px;left:8px;background:#ee4d2d;color:#fff;font-size:11px;font-weight:900;padding:4px 8px;border-radius:6px}.card b{font-size:13px;display:block;line-height:1.3;padding:8px 8px 2px;min-height:36px}.price{color:#ee4d2d;font-weight:900;font-size:16px;padding:0 8px}.old{font-size:11px;color:#999;text-decoration:line-through}.disc{font-size:11px;color:#ee4d2d;font-weight:800}.terjual{font-size:11px;color:#666;padding:2px 8px}
.btn2{background:#ee4d2d;color:#fff;border:0;padding:11px 14px;border-radius:8px;font-weight:800;cursor:pointer}.btn-green{background:#22c55e;color:#fff;border:0;padding:9px 12px;border-radius:8px;font-weight:800;cursor:pointer}.btn-grey{background:#ccc;color:#666;border:0;padding:9px 12px;border-radius:8px;font-weight:800}
.box{margin:10px 12px;background:#fff;padding:14px;border-radius:12px;display:none;border:1px solid #eee}input,select{width:100%;padding:11px;margin:5px 0;border:1px solid #ddd;border-radius:8px;font-size:14px}
.order{border:1px solid #eee;border-radius:8px;padding:10px;margin:8px 0;background:#fafafa;font-size:13px;line-height:1.5}
.status{display:inline-block;padding:4px 8px;border-radius:999px;font-weight:800;font-size:11px}.s-menunggu{background:#fff3cd}.s-proses{background:#cfe2ff}.s-kirim{background:#e0c8ff}.s-selesai{background:#d1e7dd}.s-batal{background:#f8d7da}
.badge{background:#ee4d2d;color:#fff;padding:3px 8px;border-radius:999px;font-size:11px;font-weight:800}
.close{background:#ee4d2d;color:#fff;border:0;padding:6px 10px;border-radius:999px;font-weight:800;cursor:pointer;float:right}
.bottom{position:fixed;bottom:0;left:0;right:0;background:#fff;border-top:1px solid #ddd;display:flex;height:62px;z-index:100}.bottom button{flex:1;background:none;border:0;font-size:10px;font-weight:700;color:#666;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2px}.bottom button.active{color:#ee4d2d}.bottom .ic{font-size:20px}
.cs-float{position:fixed;bottom:75px;right:12px;background:#25D366;color:#fff;width:56px;height:56px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:26px;box-shadow:0 6px 18px rgba(0,0,0,.3);z-index:250;cursor:pointer;border:0}
.setrow{display:flex;justify-content:space-between;align-items:center;padding:11px 0;border-bottom:1px solid #eee;gap:8px;font-size:13px}
.paybox{border-radius:14px;padding:14px;margin:10px 0;cursor:pointer;position:relative;color:#fff}.paybox .nomor{font-size:20px;font-weight:900;letter-spacing:1px;margin:6px 0}.paybox .copybtn{background:rgba(255,255,255,.25);color:#fff;border:1px solid rgba(255,255,255,.5);padding:6px 10px;border-radius:999px;font-size:11px;font-weight:800;cursor:pointer}.paybox.active{outline:3px solid #000;outline-offset:2px}.pay-dana{background:linear-gradient(135deg,#4a00e0,#8e2de2)}.pay-gopay{background:linear-gradient(135deg,#00aa13,#00d426)}.pay-seabank{background:linear-gradient(135deg,#ff7a00,#ff9a3d)}
.pay-check{position:absolute;top:10px;right:10px;background:#fff;color:#000;width:24px;height:24px;border-radius:50%;display:none;align-items:center;justify-content:center;font-weight:900}.paybox.active .pay-check{display:flex}
.cart-item{display:flex;gap:10px;align-items:center;border:1px solid #eee;border-radius:10px;padding:10px;margin:8px 0}.cart-item img{width:55px;height:55px;object-fit:cover}.qty{display:flex;gap:6px;align-items:center;margin-top:6px}.qty button{width:28px;height:28px;border:1px solid #ddd;border-radius:6px;background:#fff;font-weight:900;cursor:pointer}
.modal{position:fixed;inset:0;background:rgba(0,0,0,.6);z-index:300;display:none;align-items:flex-end;justify-content:center}.modal.open{display:flex}.modal-content{background:#fff;width:100%;max-height:92vh;overflow:auto;border-radius:18px 18px 0 0;padding-bottom:80px}.modal-content img{width:100%;max-height:300px;object-fit:cover}
.stat{background:#f0f0f0;border-radius:10px;padding:12px;text-align:center;flex:1}.stat b{font-size:18px;color:#ee4d2d}
.csbox{position:fixed;inset:0;background:#fff;z-index:9999;display:none;flex-direction:column}.csbox.open{display:flex}
.cshead{background:#075E54;color:#fff;padding:10px 12px;display:flex;align-items:center;gap:10px}.cshead img{width:44px;height:44px;border-radius:50%;object-fit:cover;border:2px solid #fff}
.csbody{padding:12px;flex:1;display:flex;flex-direction:column;overflow:hidden}
.faqbtn{background:#eef4ff;border:1px solid #ddd;padding:8px;border-radius:999px;margin:3px;cursor:pointer;font-size:12px;font-weight:700}
.chat-win{flex:1;overflow-y:auto;padding:10px;background:#ECE5DD;border-radius:10px;margin:8px 0}.msg{max-width:82%;padding:9px 12px;border-radius:14px;margin:6px 0;font-size:13px;line-height:1.5;word-break:break-word}.msg-user{background:#dcf8c6;margin-left:auto;border-bottom-right-radius:4px}.msg-bot{background:#fff;margin-right:auto;border-bottom-left-radius:4px}.msg-admin{background:#e3f2fd;margin-right:auto;border:1px solid #90caf9}.msg-time{font-size:10px;color:#888;display:block;margin-top:4px}.chat-input{display:flex;gap:6px;margin-top:8px}.chat-input input{flex:1;margin:0}.chat-input button{width:52px;background:#25D366;color:#fff;border:0;border-radius:8px;font-size:18px;font-weight:900;cursor:pointer}.chat-notif{background:#fff3cd;border:1px solid #ffc107;padding:8px;border-radius:8px;font-size:12px;text-align:center;margin:6px 0}
.fixbox{background:#fff7ed;border:2px solid #ff7a00;border-radius:12px;padding:12px;margin:10px 0}
.detail-price{color:#ee4d2d;font-size:28px;font-weight:900}.detail-old{color:#999;text-decoration:line-through;font-size:14px}.detail-disc{background:#ee4d2d;color:#fff;font-size:12px;font-weight:900;padding:3px 6px;border-radius:6px}
.pill{display:inline-flex;align-items:center;gap:4px;border:1px solid #ddd;border-radius:999px;padding:6px 10px;font-size:12px;font-weight:800;margin:3px 3px 3px 0}.pill.green{border-color:#22c55e;color:#166534;background:#f0fdf4}.pill.blue{border-color:#3b82f6;color:#1d4ed8;background:#eff6ff}.pill.grey{border-color:#ddd;color:#666}
.shopbox{display:flex;gap:10px;align-items:center;padding:12px;border-top:1px solid #eee;border-bottom:1px solid #eee;margin:12px 0}.shopbox img{width:48px;height:48px;border-radius:50%;object-fit:cover}
.detail-action{position:fixed;bottom:0;left:0;right:0;background:#fff;border-top:1px solid #ddd;display:flex;gap:8px;padding:10px;z-index:400}.detail-action button{flex:1}
</style></head><body>
<div id="toast" style="position:fixed;top:70px;left:50%;transform:translateX(-50%) translateY(-20px);background:#111;color:#fff;padding:12px 16px;border-radius:999px;font-size:13px;font-weight:800;z-index:99999;opacity:0;pointer-events:none;transition:.3s;box-shadow:0 8px 20px rgba(0,0,0,.3);max-width:92%;text-align:center"></div>
<div class="topbar"><div class="logo" id="logoBtn">🏪 pangeranstore ✅<small>Followers, Like, Views & Free Fire</small></div><div class="topicons"><span onclick="openCS()">💬</span><span style="position:relative" onclick="showCart()">🛒<span class="cartcount" id="cartBadge">0</span></span></div></div>
<div class="wabar">💬 WA Admin: 089681720573 - Online Sekarang</div>
<div class="search"><span>🔍</span><input id="search" placeholder="Cari produk, toko, atau brand..." oninput="render()"><span>📷</span></div>
<div class="banner"><div><h2>FLASH SALE<br>-25%</h2><p>Voucher pangeran FIA</p></div><button onclick="showBox('voucherBox')">CLAIM<br>SEKARANG ⚡</button></div>
<div class="catrow"><button onclick="setTab('game')">💎<br>Diamond</button><button onclick="setTab('game')">🎮<br>Game</button><button onclick="setTab('sosmed')">▶️<br>Sosmed</button><button onclick="setTab('akun')">👤<br>Akun Game</button></div>
<div class="tabrow"><button id="tabGame" class="active" onclick="setTab('game')">🎮 Diamond Game</button><button id="tabSosmed" onclick="setTab('sosmed')">💬 Sosmed</button><button id="tabAkun" onclick="setTab('akun')">👤 Akun Game</button></div>
<div class="navmenu"><span data-cat="all" class="active" onclick="filterCat('all',this)">Semua</span><span data-cat="Free Fire" onclick="filterCat('Free Fire',this)">🔥 Free Fire</span><span data-cat="Mobile Legends" onclick="filterCat('Mobile Legends',this)">💎 ML</span><span data-cat="PUBG" onclick="filterCat('PUBG',this)">🎯 PUBG</span><span data-cat="Roblox" onclick="filterCat('Roblox',this)">🟪 Roblox</span><span data-cat="TikTok" onclick="filterCat('TikTok',this)">TikTok</span><span data-cat="Instagram" onclick="filterCat('Instagram',this)">Instagram</span><span data-cat="Genshin" onclick="filterCat('Genshin',this)">Genshin</span><span data-cat="Valorant" onclick="filterCat('Valorant',this)">Valorant</span><span onclick="showBox('voucherBox')">🎟️ Voucher</span><span onclick="showBox('lacakBox')">🔍 Lacak</span><span onclick="showMyOrders()">📦 Pesanan</span></div>
<div style="margin:10px 12px;background:#fff;padding:12px;border-radius:12px;display:flex;gap:10px;align-items:center"><img src="/admin.jpg" onerror="this.src='https://cdn-icons-png.flaticon.com/512/3046/3046121.png'" style="width:56px;height:56px;border-radius:50%;object-fit:cover;border:2px solid #ee4d2d"><div><b>pangeranstore ✅</b><br><small>⭐ 4.9 • 2.3rb Penjualan • ● Online<br>CS: <b>089681720573</b></small></div><button class="btn2" style="margin-left:auto" onclick="openCS()">Chat</button></div>
<div style="margin:0 12px;background:#fff;padding:12px;border-radius:12px;font-size:13px"><b>💳 Metode Pembayaran:</b> 💜 DANA <b>0895341345935</b> | 💚 GOPAY <b>0895341345935</b> | 🧡 SEABANK <b>901558398761</b><br><small>WA Admin beda ya: <b>089681720573</b></small></div>
<div id="voucherBox" class="box"><button class="close" onclick="hide('voucherBox')">X</button><h3>🎟️ Klaim Voucher</h3><div id="voucherList"></div><div id="myVoucherList"></div></div>
<div id="lacakBox" class="box"><button class="close" onclick="hide('lacakBox')">X</button><h3>🔍 Lacak Pesanan</h3><input id="lacakInput" placeholder="No Order: BH-xxxxx"><button class="btn2" style="width:100%" onclick="lacakPesanan()">Lacak Sekarang</button><div id="lacakHasil" style="margin-top:10px"></div></div>
<div id="auth" class="box"><button class="close" onclick="hide('auth')">X</button><h3>Masuk / Daftar</h3><input id="u" placeholder="Username"><input id="p" type="password" placeholder="Password"><button class="btn2" style="width:100%" onclick="login()">Masuk</button></div>
<div id="cartBox" class="box"><button class="close" onclick="hide('cartBox')">X</button><h3>🛒 Keranjang Belanja</h3><div id="cartList"></div><div id="cartTotal"></div><button class="btn2" style="width:100%;margin-top:8px;background:#22c55e" onclick="checkoutDariKeranjang()">✅ Checkout Keranjang</button></div>
<div id="checkoutBox" class="box"><button class="close" onclick="hide('checkoutBox')">X</button><h3>💳 Pembayaran</h3><div id="checkoutItems"></div><input id="alamat" placeholder="Username / ID FF / ID ML + Server + No WA (wajib)"><input id="kodeDiskon" placeholder="Kode voucher yang SUDAH DIKLAIM"><button class="btn2" style="width:100%" onclick="applyDiskon()">Gunakan Voucher</button><div id="diskonInfo"></div><h4 style="margin:12px 0 6px">✨ Pilih Metode Pembayaran:</h4><div class="paybox pay-dana active" id="payDANA" onclick="pilihBayar('DANA')"><div class="pay-check">✓</div><small>💜 DANA - PANGERAN STORE</small><div class="nomor">0895 3413 4593</div><small>a.n Pangeran • BUKAN nomor WA!</small><br><button class="copybtn" onclick="event.stopPropagation();salinNomor('0895341345935','DANA')">📋 Salin Nomor DANA</button></div><div class="paybox pay-gopay" id="payGOPAY" onclick="pilihBayar('GOPAY')"><div class="pay-check">✓</div><small>💚 GOPAY - PANGERAN STORE</small><div class="nomor">0895 3413 4593</div><small>a.n Pangeran • BUKAN nomor WA!</small><br><button class="copybtn" onclick="event.stopPropagation();salinNomor('0895341345935','GOPAY')">📋 Salin Nomor GOPAY</button></div><div class="paybox pay-seabank" id="paySEABANK" onclick="pilihBayar('SEABANK')"><div class="pay-check">✓</div><small>🧡 SEABANK - PANGERAN STORE</small><div class="nomor">9015 5839 8761</div><small>a.n Pangeran</small><br><button class="copybtn" onclick="event.stopPropagation();salinNomor('901558398761','SEABANK')">📋 Salin Nomor SEABANK</button></div><div id="checkoutTotal" style="font-weight:900;margin:10px 0"></div><label style="font-size:12px;font-weight:800">Upload Bukti Bayar:</label><input type="file" id="buktiFile" accept="image/*"><img id="buktiPreview" style="width:100%;max-height:200px;object-fit:contain;display:none;margin:8px 0;border-radius:8px"><button class="btn2" style="width:100%;margin-top:8px;background:#22c55e" onclick="checkout()">✅ Bayar & Kirim ke WA Admin (089681720573)</button></div>
<div id="myOrders" class="box"><button class="close" onclick="hide('myOrders')">X</button><h3>📦 Pesanan Saya</h3><div id="myOrdersList"></div><button class="btn2" onclick="loadMyOrders()">Refresh Status</button></div>
<div id="adminBox" class="box"><button class="close" onclick="hide('adminBox')">X</button><h3>Admin - Khusus Pangeran 🔒</h3><p style="font-size:12px;color:#666">CUMAN LU yang bisa buka ini! Password: pangeran123 - Jangan kasih ke siapapun!</p><div id="adminLogin"><input id="adminPass" type="password" placeholder="Password Admin"><button class="btn2" style="width:100%" onclick="adminLogin()">Buka Admin</button></div><div id="adminPanel" style="display:none"><h4>📊 Statistik Toko</h4><div style="display:flex;gap:8px;margin:8px 0"><div class="stat"><b id="statOrder">0</b><br><small>Total Order</small></div><div class="stat"><b id="statOmset">Rp 0</b><br><small>Total Omset</small></div><div class="stat"><b id="statChat">0</b><br><small>Chat Masuk</small></div></div><div id="adminChatNotif" style="display:none;background:#f8d7da;padding:10px;border-radius:8px;font-weight:800;color:#842029;margin:8px 0">🔴 ADA CHAT BARU! Customer minta hubungkan ke Admin!</div><div class="fixbox"><h4>🔧 Perbaiki Foto Ngacak - Sekali Pencet!</h4><p style="font-size:12px;line-height:1.5;margin:6px 0">Foto yang masih icon / sama semua, perbaiki di sini! Pencet tombol, muncul list produk ngacak. Pencet Ganti Foto -> Pilih dari album -> Otomatis lanjut!</p><p style="font-size:12px;font-weight:800" id="fixProgress">Progress: -</p><button class="btn2" style="width:100%;background:#ff7a00" onclick="bukaPerbaikiFoto()">🔧 Buka Perbaiki Foto Ngacak</button><div id="fixList"></div></div><h4>📸 Foto Profil Toko</h4><img src="/admin.jpg" onerror="this.src='https://cdn-icons-png.flaticon.com/512/3046/3046121.png'" style="width:80px;height:80px;object-fit:cover;border-radius:50%;border:3px solid #ee4d2d"><br><input type="file" id="profilFile" accept="image/*"><button class="btn2" style="margin-top:6px" onclick="uploadProfil()">💾 Simpan Foto Profil dari Album</button><h4 style="margin:10px 0 6px">💬 Chat Customer</h4><div id="adminChatList"></div><h4 style="margin:10px 0 6px">Tambah Produk Baru - Foto dari Album + Pilih Kategori!</h4><input id="pNama" placeholder="Nama Produk, contoh: Akun FF Sultan Baru"><label style="font-size:12px;font-weight:800">Pilih Kategori - Biar langsung masuk ke tab yang bener!</label><select id="pKategori"><option value="game">🎮 Diamond Game - Diamond FF, ML, PUBG, Robux</option><option value="sosmed">💬 Sosmed - Followers, Like, Views</option><option value="akun">👤 Akun Game - Akun FF, Akun ML, Akun PUBG</option></select><input id="pHarga" type="number" placeholder="Harga"><input id="pDesc" placeholder="Deskripsi Detail Produk"><input type="file" id="pFotoFile" accept="image/*"><img id="pFotoPreview" style="width:100px;height:100px;object-fit:cover;display:none;margin:8px 0;border-radius:8px"><button class="btn2" style="width:100%" onclick="addProduct()">+ Tambah Produk (Foto dari Album + Kategori Otomatis)</button><h4 style="margin:14px 0 6px">Kelola Produk - Edit Foto dari Album! CUMAN LU!</h4><div id="adminProducts"></div><h4>Pesanan Masuk</h4><div id="adminList"></div><button class="btn2" onclick="loadAdmin()">Refresh Semua</button></div></div>
<div id="settingBox" class="box"><button class="close" onclick="hide('settingBox')">X</button><h3>⚙️ Pengaturan</h3><div class="setrow"><span>Akun Saya</span><span id="settingAkunLabel">Belum login</span></div><div class="setrow"><span>Voucher Saya</span><button class="btn2" onclick="showBox('voucherBox')">Lihat</button></div><div class="setrow"><span>Chat CS (WA: 089681720573)</span><button class="btn2" style="background:#25D366" onclick="openCS()">Chat CS</button></div><div class="setrow"><span>Keluar Akun</span><button class="btn2" onclick="logout()">Keluar</button></div><div class="setrow"><span>Admin (Cuman Lu!)</span><button class="btn2" onclick="showBox('adminBox')">Buka Admin</button></div><div style="font-size:12px;line-height:1.6;margin-top:10px;background:#fff7ed;padding:10px;border-radius:8px"><b>WA Admin:</b> 089681720573<br><b>Bayar:</b> DANA/GOPAY 0895341345935 | SEABANK 901558398761</div></div>
<div class="section"><h2 id="judulTab">Produk Terlaris</h2><span style="color:#ee4d2d;font-size:13px;font-weight:800">Lihat Semua ></span></div>
<div class="grid" id="grid"></div>
<div class="section"><h2>⭐ Produk Lainnya ⭐</h2><span></span></div>
<div class="grid" id="grid2"></div>
<div style="margin:14px 12px;background:#fff;padding:14px;border-radius:12px;font-size:13px;line-height:1.6"><h3>⭐ Kenapa 2.300+ Orang Beli di Pangeran Store?</h3><p>✅ <b>Proses Kilat</b> - Diamond 1-10 menit, Akun FF max 1x24 jam<br>✅ <b>100% Resmi & Aman</b> - Garansi Uang Kembali<br>✅ <b>CS Fast Respon</b> - WA: 089681720573<br>✅ <b>Harga Termurah</b> - Voucher pangeran 20% / FIA 30%</p><h3 style="margin-top:10px">💬 Testimoni</h3><p>"Diamond FF masuk 5 menit!" - Andi, Jakarta ⭐⭐⭐⭐⭐</p><p>"Akun FF Sultan asli, fotonya sesuai 100%!" - Raka, Bandung ⭐⭐⭐⭐⭐</p><p>"CS fast respon!" - FIA, Surabaya ⭐⭐⭐⭐⭐</p></div>
<div class="bottom"><button id="navHome" class="active" onclick="navGo('home')"><span class="ic">🏠</span>Home</button><button onclick="setTab('game');hideAll();window.scrollTo({top:0,behavior:'smooth'})"><span class="ic">🎮</span>Game</button><button onclick="setTab('sosmed');hideAll();window.scrollTo({top:0,behavior:'smooth'})"><span class="ic">💬</span>Sosmed</button><button onclick="setTab('akun');hideAll();window.scrollTo({top:0,behavior:'smooth'})"><span class="ic">👤</span>Akun</button><button id="navCS" onclick="navGo('cs')"><span class="ic">💬</span>CS</button><button id="navSet" onclick="navGo('setting')"><span class="ic">⚙️</span>Setting</button></div>
<button class="cs-float" onclick="openCS()">💬</button>
<div id="csBox" class="csbox"><div class="cshead"><button style="background:none;border:0;color:#fff;font-size:24px" onclick="closeCS()">←</button><img src="/admin.jpg" onerror="this.src='https://cdn-icons-png.flaticon.com/512/3046/3046121.png'"><div style="flex:1"><b>CS pangeranstore</b><br><small>WA Admin 089681720573 • Online</small></div><button style="background:none;border:0;color:#fff;font-size:22px;font-weight:900" onclick="closeCS()">X</button></div><div class="csbody"><div style="background:#eef4ff;padding:10px;border-radius:10px;font-size:13px;line-height:1.5">Halo! Saya CS Pangeran Store! 👋<br>WA: <b>089681720573</b> | Bayar: <b>0895341345935 / 901558398761</b><br>Ketik: <b>harga</b> / <b>akun</b> / <b>bayar</b> / <b>BH-12345</b> / <b>hubungkan admin</b></div><div><button class="faqbtn" onclick="cepatChat('harga')">💰 Harga</button><button class="faqbtn" onclick="cepatChat('akun')">👑 Akun FF</button><button class="faqbtn" onclick="cepatChat('bayar')">💳 Cara Bayar</button><button class="faqbtn" onclick="cepatChat('hubungkan admin')">🧑‍💼 Hubungkan Admin</button></div><div id="chatNotif" class="chat-notif" style="display:none">⏳ Menghubungkan ke Admin...</div><div class="chat-win" id="chatWin"></div><div class="chat-input"><input id="chatInput" placeholder="Ketik pesan..."><button onclick="kirimChat()">➤</button></div><button class="btn2" style="background:#25D366;width:100%;margin-top:8px" onclick="toWA()">Chat via WhatsApp (089681720573)</button></div></div>
<div id="detailModal" class="modal" onclick="if(event.target==this)closeDetail()"><div class="modal-content"><button class="close" style="position:sticky;top:10px;z-index:10" onclick="closeDetail()">X</button><img id="detailImg"><div style="padding:14px"><div id="detailNama" style="font-size:17px;font-weight:900;line-height:1.3"></div><div style="margin:10px 0"><span class="detail-price" id="detailHarga"></span> <span class="detail-old" id="detailOld"></span> <span class="detail-disc" id="detailDisc"></span></div><div style="font-size:13px;color:#666" id="detailMeta"></div><div style="margin:10px 0" id="detailBadges"></div><div class="shopbox"><img src="/admin.jpg" onerror="this.src='https://cdn-icons-png.flaticon.com/512/3046/3046121.png'"><div style="flex:1"><b>PangeranStore v12 ✅</b><br><small>Aktif 5 menit lalu • Kota Jakarta</small></div><button class="btn2" style="background:#fff;color:#ee4d2d;border:1px solid #ee4d2d" onclick="openCS()">Kunjungi Toko</button></div><h3 style="margin:10px 0 6px">Deskripsi Produk</h3><p id="detailDesc" style="font-size:13px;line-height:1.7;white-space:pre-line"></p><h3 style="margin:14px 0 6px">Cara Beli</h3><p id="detailCara" style="font-size:13px;line-height:1.7"></p><h3 style="margin:14px 0 6px">Kontak & Pembayaran</h3><p style="font-size:13px;line-height:1.7">💬 CS WA: <b>089681720573</b> • Respon cepat 09:00 - 21:00 WIB<br>💳 Payment DANA: <b>0895341345935</b> • a/n PangeranStore<br>🧡 SEABANK: <b>901558398761</b><br><small>⚠️ Produk digital. Pastikan ID benar, kesalahan ID bukan tanggung jawab kami.</small></p></div></div><div class="detail-action"><button class="btn2" style="background:#fff;color:#333;border:1px solid #ddd" onclick="openCS()">💬 Chat</button><button class="btn2" style="background:#fff;color:#333;border:1px solid #ddd" id="detailKeranjangBtn">🛒 Keranjang</button><button class="btn2" id="detailBeliBtn" style="flex:2">BELI SEKARANG</button></div></div>
<input type="file" id="hiddenFotoInput" accept="image/*" style="display:none">
<script>
let products=[];let cart=[];try{cart=JSON.parse(localStorage.getItem('bh_cart')||'[]');cart=cart.map(c=>({...c,qty:c.qty||1}))}catch(e){cart=[]}let user=localStorage.getItem('bh_user')||'';let adminPass='';let logoClick=0;let catFilter='all';let tabAktif='game';let diskonAktif=false;let diskonPersen=0;let diskonKode='';let currentEditId=null;let metodeBayar='DANA';let buktiBase64='';let checkoutItems=[];let chatPoll=null;let profilBase64='';let fixMode=false;
function showToast(msg){let t=document.getElementById('toast');t.innerHTML=msg;t.style.opacity='1';t.style.transform='translateX(-50%) translateY(0)';t.style.pointerEvents='auto';clearTimeout(window._toastTimer);window._toastTimer=setTimeout(()=>{t.style.opacity='0';t.style.transform='translateX(-50%) translateY(-20px)';t.style.pointerEvents='none';},2200);}
function isNgacak(img){return !img || img.includes('flaticon') || img.includes('cdn-icons');}
function updateFixProgress(){let total=products.length;let sudah=products.filter(x=>!isNgacak(x.img)).length;let el=document.getElementById('fixProgress');if(el)el.innerText='Progress: Udah bener '+sudah+' / '+total+' produk. Sisa ngacak: '+(total-sudah);}
function bukaPerbaikiFoto(){fixMode=true;let list=products.filter(x=>isNgacak(x.img));updateFixProgress();if(!list.length){document.getElementById('fixList').innerHTML='<p style="color:green;font-weight:800">✅ Semua foto udah bener! Gak ada yang ngacak lagi!</p>';return;}document.getElementById('fixList').innerHTML='<h4>Produk yang fotonya masih ngacak / icon:</h4>'+list.map((x,i)=>`<div class="order"><img src="${x.img}" style="width:60px;height:60px;object-fit:cover"><b>${i+1}. ${x.n}</b> - ${x.cat}<br><small style="color:red">⚠️ Foto masih icon bawaan!</small><br><button class="btn2" style="background:#22c55e;margin-top:6px" onclick="pickFotoGaleri(${x.id},true)">📸 Ganti Foto dari Album - Lanjut Otomatis!</button></div>`).join('');document.getElementById('fixList').scrollIntoView({behavior:'smooth'});}
function deskripsiBeneran(x){
  let n=x.n.toLowerCase();
  if(n.includes('akun')) return `✅ Full Data Aman • Email & Password bisa diubah 100%\n✅ Foto Asli 100% • Sesuai dengan akun yang akan diberikan\n✅ Garansi 14 Hari • Garansi login & keamanan 14 hari setelah pembelian\n\n${x.n} - Akun Original 100%, Bukan Hasil Hack. Full Data Aman, Bisa Ganti Email, Password & No HP Sendiri. Garansi Uang Kembali Jika Akun Bermasalah.`;
  if(n.includes('diamond')||n.includes('uc')||n.includes('robux')||n.includes('valorant')||n.includes('genshin')||n.includes('honor')||n.includes('membership')||n.includes('weekly')||n.includes('starlight')) return `✅ 100% Resmi Aman Legal • Bukan Diamond Ilegal / Refund\n✅ Proses Otomatis 1-10 Menit • 24 Jam Online\n✅ Garansi Uang Kembali Jika Tidak Masuk\n\n${x.n} - Top Up Resmi & Legal. Proses Kilat, Aman, Anti Banned. Harga Termurah, Sudah Termasuk Biaya Admin.`;
  if(n.includes('followers')||n.includes('like')||n.includes('views')) return `✅ 100% Akun Asli & Aktif • Bukan Bot Abal-Abal\n✅ Proses Mulai 1-30 Menit • Masuk Bertahap Agar Aman & Natural\n✅ Garansi Refill 30 Hari • Kalo Turun, Isi Ulang GRATIS!\n✅ Aman, Tanpa Password, Cukup Username / Link\n\n${x.n} - Followers/Like/Views Asli. Pastikan Akun TIDAK Private. Salah Username = Gagal & Tidak Refund.`;
  return x.desc||'Produk Original Pangeran Store - 100% Resmi, Aman & Garansi.';
}
function caraBeliBeneran(x){
  let n=x.n.toLowerCase();
  if(n.includes('akun')) return `1. Klik tombol "BELI SEKARANG" lalu lakukan pemesanan<br>2. Pilih pembayaran via DANA / GOPAY / SEABANK<br>3. Setelah pembayaran berhasil, data akun akan dikirim via Chat / WA max 1x24 jam`;
  if(n.includes('followers')||n.includes('like')||n.includes('views')) return `1. Klik "BELI SEKARANG"<br>2. Masukkan Username / Link Yang Benar, Pastikan Akun TIDAK Private<br>3. Bayar via DANA / GOPAY / SEABANK<br>4. Pesanan otomatis diproses 1-30 menit`;
  return `1. Klik tombol "BELI SEKARANG"<br>2. Masukkan ID / Username Yang Benar<br>3. Pilih pembayaran via DANA / GOPAY / SEABANK<br>4. Diamond / UC / Robux akan masuk otomatis 1-15 menit`;
}
function badgeBeneran(x){
  let n=x.n.toLowerCase();
  if(n.includes('akun')) return `<span class="pill green">✅ 100% Resmi</span><span class="pill blue">✅ Akun Original</span><span class="pill blue">✅ Full Data Aman</span><span class="pill grey">Garansi 14 Hari</span>`;
  if(n.includes('followers')||n.includes('like')||n.includes('views')) return `<span class="pill green">✅ 100% Resmi</span><span class="pill blue">✅ Asli & Aktif</span><span class="pill grey">Garansi Refill 30 Hari</span>`;
  return `<span class="pill green">✅ 100% Resmi</span><span class="pill blue">✅ Proses 1-10 Menit</span><span class="pill grey">Garansi Uang Kembali</span>`;
}
function setTab(tab){tabAktif=tab;catFilter='all';document.querySelectorAll('.navmenu span').forEach(d=>d.classList.remove('active'));let first=document.querySelector('.navmenu span');if(first)first.classList.add('active');document.querySelectorAll('.tabrow button').forEach(b=>b.classList.remove('active'));if(tab=='game')document.getElementById('tabGame').classList.add('active');if(tab=='sosmed')document.getElementById('tabSosmed').classList.add('active');if(tab=='akun')document.getElementById('tabAkun').classList.add('active');let j=document.getElementById('judulTab');if(j)j.innerText=tab=='game'?'Produk Terlaris':tab=='sosmed'?'💬 SOSMED':tab=='akun'?'👤 AKUN GAME':'Produk Terlaris';render();window.scrollTo({top:0,behavior:'smooth'});}
function isGame(x){return ['Free Fire','Mobile Legends','PUBG','Roblox','Genshin','Valorant','Honor of Kings'].includes(x.cat)}
function isSosmed(x){return ['TikTok','Instagram','Views','Like'].includes(x.cat)}
function isAkun(x){return x.cat=='Akun Game'}
function getClaimed(){try{return JSON.parse(localStorage.getItem('bh_voucher_'+user)||'[]')}catch(e){return[]}}
function saveClaimed(l){localStorage.setItem('bh_voucher_'+user,JSON.stringify(l))}
function saveCart(){localStorage.setItem('bh_cart',JSON.stringify(cart));updateCartBadge();}
function updateCartBadge(){let total=cart.reduce((a,b)=>a+(b.qty||1),0);let badge=document.getElementById('cartBadge');if(badge){badge.innerText=total;badge.style.display=total>0?'flex':'none';}}
function renderVoucher(){let el=document.getElementById('voucherList');if(!el)return;let claimed=getClaimed();let vouchers=[{kode:'pangeran',persen:20,desc:'Diskon 20% Semua Produk'},{kode:'FIA',persen:30,desc:'Diskon 30% Semua Produk'}];el.innerHTML=vouchers.map(v=>{let sudah=claimed.includes(v.kode.toLowerCase());return `<div style="display:flex;justify-content:space-between;align-items:center;border:2px dashed #ee4d2d;border-radius:8px;padding:12px;margin:8px 0"><div><b>🎟️ ${v.kode} - ${v.persen}%</b><br><small>${v.desc}</small></div><button class="${sudah?'btn-grey':'btn-green'}" onclick="klaimVoucher('${v.kode}')" ${sudah?'disabled':''}>${sudah?'✅ Diklaim':'Klaim'}</button></div>`}).join('');document.getElementById('myVoucherList').innerHTML='<h4>Voucher Saya:</h4>'+(claimed.length?claimed.map(c=>'<span class="badge">'+c+' ✅</span> ').join(''):'<p style="font-size:12px">Belum ada voucher. Klaim dulu!</p>');}
function klaimVoucher(kode){if(!user){showToast('Login dulu baru bisa klaim!');showBox('auth');return;}let claimed=getClaimed();let k=kode.toLowerCase();if(claimed.includes(k)){showToast('Sudah diklaim!');return;}claimed.push(k);saveClaimed(claimed);showToast('✅ Berhasil klaim '+kode+'!');renderVoucher();}
function salinNomor(nomor,metode){navigator.clipboard.writeText(nomor).then(()=>showToast('Nomor '+metode+' '+nomor+' disalin!')).catch(()=>{prompt('Salin nomor ini:',nomor)});}
function pilihBayar(m){metodeBayar=m;document.querySelectorAll('.paybox').forEach(e=>e.classList.remove('active'));if(m=='DANA')document.getElementById('payDANA').classList.add('active');if(m=='GOPAY')document.getElementById('payGOPAY').classList.add('active');if(m=='SEABANK')document.getElementById('paySEABANK').classList.add('active');renderCheckoutTotal();}
document.getElementById('buktiFile').addEventListener('change',function(e){let file=e.target.files[0];if(!file)return;let reader=new FileReader();reader.onload=function(ev){buktiBase64=ev.target.result;let img=document.getElementById('buktiPreview');img.src=buktiBase64;img.style.display='block';};reader.readAsDataURL(file);});
document.getElementById('profilFile').addEventListener('change',function(e){let file=e.target.files[0];if(!file)return;let reader=new FileReader();reader.onload=function(ev){profilBase64=ev.target.result;showToast('Foto profil dipilih! Pencet Simpan!');};reader.readAsDataURL(file);});
async function uploadProfil(){if(!profilBase64)return showToast('Pilih foto dulu!');await fetch('/api/admin/upload_profil',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({pass:adminPass,img:profilBase64})});showToast('Foto profil disimpan!');location.reload();}
async function lacakPesanan(){let id=document.getElementById('lacakInput').value.trim().toUpperCase();if(!id)return showToast('Isi No Order dulu!');let r=await fetch('/api/track?id='+encodeURIComponent(id));let o=await r.json();if(o.error){document.getElementById('lacakHasil').innerHTML='<p style="color:red">❌ No Order tidak ditemukan!</p>';return;}document.getElementById('lacakHasil').innerHTML=`<div class="order"><b>${o.id}</b> - ${statusHtml(o.status)}<br>${o.items.map(x=>x.n).join(', ')}<br><b>Bayar: Rp ${(o.totalBayar||o.total).toLocaleString('id-ID')}</b> via ${o.metodeBayar||'-'}<br>Target: ${o.alamat}<br><small>${o.waktu}</small></div>`;}
function getChatUser(){if(!user){let g=localStorage.getItem('bh_guest');if(!g){g='Guest-'+Math.floor(Math.random()*9000+1000);localStorage.setItem('bh_guest',g);}return g;}return user;}
function openCS(){document.getElementById('csBox').classList.add('open');loadChat();if(chatPoll)clearInterval(chatPoll);chatPoll=setInterval(loadChat,3000);}
function closeCS(){document.getElementById('csBox').classList.remove('open');if(chatPoll)clearInterval(chatPoll);}
async function loadChat(){let u=getChatUser();let r=await fetch('/api/chat?user='+encodeURIComponent(u));let msgs=await r.json();let win=document.getElementById('chatWin');if(!msgs.length){win.innerHTML='<div class="msg msg-bot">Halo kak! 👋 Saya CS Pangeran Store! Ketik <b>akun</b>, <b>harga</b>, <b>bayar</b>, <b>BH-12345</b>, atau <b>hubungkan admin</b>! WA: 089681720573</div>';return;}win.innerHTML=msgs.map(m=>{let cls=m.from=='user'?'msg-user':m.from=='admin'?'msg-admin':'msg-bot';let label=m.from=='admin'?'<b>🧑‍💼 Admin:</b><br>':m.from=='bot'?'<b>🤖 CS Bot:</b><br>':'';return `<div class="msg ${cls}">${label}${m.text}<span class="msg-time">${m.waktu||''}</span></div>`}).join('');win.scrollTop=win.scrollHeight;}
async function kirimChat(){let inp=document.getElementById('chatInput');let txt=inp.value.trim();if(!txt)return;let u=getChatUser();inp.value='';await fetch('/api/chat/send',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({user:u,text:txt})});if(txt.toLowerCase().includes('hubungkan')||txt.toLowerCase().includes('admin')){document.getElementById('chatNotif').style.display='block';}loadChat();}
function cepatChat(txt){document.getElementById('chatInput').value=txt;kirimChat();}
document.getElementById('chatInput').addEventListener('keypress',function(e){if(e.key=='Enter')kirimChat();});
function navGo(p){document.querySelectorAll('.bottom button').forEach(b=>b.classList.remove('active'));if(p=='home'){document.getElementById('navHome').classList.add('active');hideAll();window.scrollTo({top:0,behavior:'smooth'});}if(p=='cs'){document.getElementById('navCS').classList.add('active');openCS();}if(p=='setting'){document.getElementById('navSet').classList.add('active');showBox('settingBox');}}
function logout(){if(!confirm('Yakin mau keluar?'))return;localStorage.removeItem('bh_user');user='';updateLoginUI();hide('settingBox');showToast('Berhasil keluar!');}
function filterCat(c,el){catFilter=c;document.querySelectorAll('.navmenu span').forEach(d=>d.classList.remove('active'));if(el)el.classList.add('active');render();}
document.getElementById('logoBtn').onclick=()=>{logoClick++;if(logoClick>=5){logoClick=0;showBox('adminBox');}setTimeout(()=>logoClick=0,2000)};
function toWA(){window.open('https://wa.me/6289681720573?text=Halo%20Pangeran%20Store!%20Mau%20order','_blank')}
function hide(id){var e=document.getElementById(id);if(e)e.style.display='none'}
function hideAll(){['auth','cartBox','checkoutBox','myOrders','adminBox','settingBox','voucherBox','lacakBox'].forEach(hide)}
function showBox(id){if(id=='auth' && user){showToast('Kamu sudah login sebagai '+user+'!');return;}hideAll();let e=document.getElementById(id);if(!e)return;e.style.display='block';if(id=='voucherBox')renderVoucher();e.scrollIntoView({behavior:'smooth',block:'start'})}
function updateLoginUI(){let s=document.getElementById('settingAkunLabel');if(s)s.innerText=user?('Login sebagai '+user):'Belum login';renderVoucher();updateCartBadge();}
async function loadProducts(){try{let r=await fetch('/api/products');products=await r.json();}catch(e){}render();updateLoginUI();updateFixProgress();}
function openDetail(idx){let x=products[idx];if(!x)return;let hrg=Math.floor(x.p*0.75);document.getElementById('detailImg').src=x.img;document.getElementById('detailNama').innerText=x.n+' - Top Up Resmi Instant';document.getElementById('detailHarga').innerText='Rp '+hrg.toLocaleString('id-ID');document.getElementById('detailOld').innerText='Rp '+x.p.toLocaleString('id-ID');document.getElementById('detailDisc').innerText='-25%';document.getElementById('detailMeta').innerText='⭐ 4.9 • '+x.terjual+' Terjual • Stok: '+x.stok+' • Kategori: '+x.cat;document.getElementById('detailBadges').innerHTML=badgeBeneran(x);document.getElementById('detailDesc').innerText=deskripsiBeneran(x);document.getElementById('detailCara').innerHTML=caraBeliBeneran(x);document.getElementById('detailBeliBtn').onclick=()=>{closeDetail();beliLangsung(idx);};document.getElementById('detailKeranjangBtn').onclick=()=>{closeDetail();addToCart(idx);};document.getElementById('detailModal').classList.add('open');}
function closeDetail(){document.getElementById('detailModal').classList.remove('open');}
function cardHtml(x,idx){let hrg=Math.floor(x.p*0.75);let tag=x.cat=='Akun Game'?'👑 AKUN':x.n.includes('140')?'🔥 TERLARIS':'';return `<div class="card"><div class="imgwrap"><span class="badge-resmi">100% Resmi</span><img src="${x.img}" onclick="openDetail(${idx})" onerror="this.src='https://cdn-icons-png.flaticon.com/512/159/159604.png'"></div><b onclick="openDetail(${idx})" style="cursor:pointer">${x.n}</b><div class="price">Rp ${hrg.toLocaleString('id-ID')} <span class="old">Rp ${x.p.toLocaleString('id-ID')}</span> <span class="disc">-25%</span></div><div class="terjual">⭐ 4.9 • Terjual ${x.terjual} ${tag?('• '+tag):''}</div></div>`}
function render(){let q=(document.getElementById('search')?.value||'').toLowerCase();let list=products.map((x,i)=>({...x,_i:i})).filter(x=>x.n.toLowerCase().includes(q));if(tabAktif=='game')list=list.filter(x=>isGame(x));if(tabAktif=='sosmed')list=list.filter(x=>isSosmed(x));if(tabAktif=='akun')list=list.filter(x=>isAkun(x));if(catFilter!='all')list=list.filter(x=>x.cat.toLowerCase().includes(catFilter.toLowerCase()));let half=Math.ceil(list.length/2);document.getElementById('grid').innerHTML=list.slice(0,half).map(x=>cardHtml(x,x._i)).join('')||'<p style="grid-column:1/3;text-align:center;padding:20px">Produk tidak ditemukan</p>';document.getElementById('grid2').innerHTML=list.slice(half).map(x=>cardHtml(x,x._i)).join('')||'';updateLoginUI();}
function login(){let u=document.getElementById('u').value.trim(),p=document.getElementById('p').value;if(!u||!p){showToast('Isi username + password!');return;}localStorage.setItem('bh_user',u);user=u;updateLoginUI();hide('auth');showToast('Berhasil masuk! Halo, '+u+'!');}
function addToCart(i){if(products[i].stok=='Habis'){showToast('❌ Produk habis!');return;}let existing=cart.find(c=>c.id==products[i].id);if(existing){existing.qty=(existing.qty||1)+1;}else{cart.push({...products[i],qty:1});}saveCart();showToast('✅ '+products[i].n+' masuk keranjang!');}
function beliLangsung(i){if(products[i].stok=='Habis'){showToast('Produk habis!');return;}checkoutItems=[{...products[i],qty:1}];diskonAktif=false;diskonPersen=0;diskonKode='';document.getElementById('kodeDiskon').value='';openCheckout();}
function openCheckout(){showBox('checkoutBox');renderCheckoutItems();}
function renderCheckoutItems(){document.getElementById('checkoutItems').innerHTML=checkoutItems.map(x=>`<div class="cart-item"><img src="${x.img}"><div><b>${x.n}</b><br>Rp ${x.p.toLocaleString('id-ID')} x ${x.qty}<br><b>Rp ${(x.p*x.qty).toLocaleString('id-ID')}</b></div></div>`).join('');renderCheckoutTotal();}
function hitungCheckout(){let t=checkoutItems.reduce((a,b)=>a+b.p*(b.qty||1),0);if(diskonAktif)return {total:t,potong:Math.floor(t*diskonPersen/100),bayar:t-Math.floor(t*diskonPersen/100)};return {total:t,potong:0,bayar:t}}
function renderCheckoutTotal(){let h=hitungCheckout();document.getElementById('checkoutTotal').innerHTML=`Total: Rp ${h.total.toLocaleString('id-ID')}<br>${h.potong?`Voucher ${diskonKode} (-${diskonPersen}%): -Rp ${h.potong.toLocaleString('id-ID')}<br>`:''}<span style="color:#ee4d2d;font-size:18px">Bayar: Rp ${h.bayar.toLocaleString('id-ID')} via ${metodeBayar}</span><br><small>Transfer ke ${metodeBayar=='DANA'?'DANA 0895341345935':metodeBayar=='GOPAY'?'GOPAY 0895341345935':'SEABANK 901558398761'} a.n Pangeran</small>`;document.getElementById('diskonInfo').innerHTML=diskonAktif?`<p style="color:green">Voucher ${diskonKode} aktif!</p>`:'';}
function showCart(){showBox('cartBox');document.getElementById('cartList').innerHTML=cart.length?cart.map((x,i)=>`<div class="cart-item"><img src="${x.img}"><div style="flex:1"><b>${x.n}</b><br>Rp ${x.p.toLocaleString('id-ID')}<div class="qty"><button onclick="ubahQty(${i},-1)">-</button><b>${x.qty||1}</b><button onclick="ubahQty(${i},1)">+</button><button onclick="hapusCart(${i})" style="width:auto;padding:0 8px;color:red">Hapus</button></div></div><b>Rp ${(x.p*(x.qty||1)).toLocaleString('id-ID')}</b></div>`).join(''):'Keranjang kosong!';let total=cart.reduce((a,b)=>a+b.p*(b.qty||1),0);document.getElementById('cartTotal').innerHTML=cart.length?`<p style="font-weight:900;text-align:right;margin-top:8px">Total: Rp ${total.toLocaleString('id-ID')}</p>`:'';}
function ubahQty(i,d){cart[i].qty=(cart[i].qty||1)+d;if(cart[i].qty<=0)cart.splice(i,1);saveCart();showCart();}
function hapusCart(i){cart.splice(i,1);saveCart();showCart();}
function checkoutDariKeranjang(){if(!cart.length)return showToast('Keranjang kosong!');checkoutItems=cart.map(c=>({...c}));diskonAktif=false;document.getElementById('kodeDiskon').value='';openCheckout();}
function applyDiskon(){let k=document.getElementById('kodeDiskon').value.trim().toLowerCase();if(!k){showToast('Isi kode voucher dulu!');return;}let claimed=getClaimed();if(!claimed.includes(k)){showToast('Voucher belum diklaim!');showBox('voucherBox');return;}if(k=='pangeran'){diskonAktif=true;diskonPersen=20;diskonKode='pangeran';}else if(k=='fia'){diskonAktif=true;diskonPersen=30;diskonKode='FIA';}else{showToast('Kode salah!');return;}showToast('Voucher '+diskonKode+' berhasil!');renderCheckoutTotal();}
async function checkout(){if(!user){showToast('Login dulu!');showBox('auth');return;}if(!checkoutItems.length)return showToast('Tidak ada produk!');let alamat=document.getElementById('alamat').value.trim();if(!alamat)return showToast('Isi Username / ID FF target + No WA!');if(!buktiBase64){if(!confirm('Belum upload bukti bayar! Lanjut tanpa bukti?'))return;}let h=hitungCheckout();let itemsFlat=[];checkoutItems.forEach(x=>{for(let i=0;i<(x.qty||1);i++)itemsFlat.push({n:x.n,p:x.p});});try{let r=await fetch('/api/order',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({user:user,items:itemsFlat,alamat:alamat,diskon:diskonAktif,diskonKode:diskonKode,diskonPersen:diskonPersen,totalBayar:h.bayar,metodeBayar:metodeBayar,bukti:buktiBase64})});let d=await r.json();let nomorBayar=metodeBayar=='DANA'?'0895341345935':metodeBayar=='GOPAY'?'0895341345935':'901558398761';let pesan=`Halo Pangeran Store! Ada ORDER BARU!%0A%0ANo Order: ${d.id}%0AUser: ${user}%0AProduk: ${checkoutItems.map(x=>x.n+' x'+(x.qty||1)).join(', ')}%0ATotal Bayar: Rp ${h.bayar.toLocaleString('id-ID')} via ${metodeBayar} (${nomorBayar})%0ATarget: ${alamat}%0A%0AMohon diproses!`;cart=cart.filter(c=>!checkoutItems.some(ch=>ch.id==c.id));saveCart();checkoutItems=[];diskonAktif=false;buktiBase64='';document.getElementById('buktiPreview').style.display='none';showToast('PESANAN BERHASIL! No: '+d.id);window.open('https://wa.me/6289681720573?text='+pesan,'_blank');showMyOrders();}catch(e){showToast('Gagal checkout! '+e.message)}}
function statusHtml(s){let cls={'Menunggu Konfirmasi':'s-menunggu','Diproses oleh Admin':'s-proses','Dikirim':'s-kirim','Selesai':'s-selesai','Dibatalkan':'s-batal'}[s]||'';return `<span class="status ${cls}">${s}</span>`}
async function showMyOrders(){showBox('myOrders');loadMyOrders();}
async function loadMyOrders(){if(!user)return document.getElementById('myOrdersList').innerHTML='Kamu belum login!';try{let r=await fetch('/api/my_orders?user='+encodeURIComponent(user));let list=await r.json();document.getElementById('myOrdersList').innerHTML=list.length?list.map(o=>`<div class="order"><b>${o.id}</b> - ${statusHtml(o.status)}<br>${o.items.map(x=>x.n).join(', ')}<br><b>Bayar: Rp ${(o.totalBayar||o.total).toLocaleString('id-ID')}</b> via ${o.metodeBayar||'-'} ${o.diskon?'<span class="badge">'+o.diskonKode+' -'+o.diskonPersen+'%</span>':''}<br>Target: ${o.alamat}<br><small>${o.waktu}</small></div>`).join(''):'Belum ada pesanan';}catch(e){document.getElementById('myOrdersList').innerHTML='Gagal load!';}}
async function adminLogin(){adminPass=document.getElementById('adminPass').value;let r=await fetch('/api/admin/check',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({pass:adminPass})});let d=await r.json();if(!d.ok)return showToast('Password salah!');document.getElementById('adminPanel').style.display='block';loadAdmin();loadAdminProducts();loadAdminChats();}
async function loadAdminChats(){let r=await fetch('/api/admin/chats?pass='+adminPass);let data=await r.json();if(data.error)return;document.getElementById('statChat').innerText=Object.keys(data).length;let needAdmin=Object.values(data).some(msgs=>msgs.some(m=>m.need_admin));document.getElementById('adminChatNotif').style.display=needAdmin?'block':'none';document.getElementById('adminChatList').innerHTML=Object.keys(data).length?Object.entries(data).map(([u,msgs])=>{let last=msgs[msgs.length-1];return `<div class="order"><b>💬 ${u}</b> ${msgs.some(m=>m.need_admin)?'<span class="badge" style="background:#dc3545">MINTA ADMIN!</span>':''}<br><small>Terakhir: ${last.text.slice(0,80)}</small><div class="chat-win" style="height:140px;flex:none">${msgs.map(m=>`<div class="msg ${m.from=='user'?'msg-user':m.from=='admin'?'msg-admin':'msg-bot'}">${m.from=='admin'?'Admin: ':m.from=='bot'?'Bot: ':''}${m.text}</div>`).join('')}</div><div class="chat-input"><input id="adminInput-${u}" placeholder="Balas ke ${u}..."><button onclick="adminBalas('${u}')">➤</button></div></div>`}).join(''):'Belum ada chat.';}
async function adminBalas(u){let inp=document.getElementById('adminInput-'+u);let txt=inp.value.trim();if(!txt)return;await fetch('/api/admin/chat_reply',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({pass:adminPass,user:u,text:txt})});inp.value='';loadAdminChats();showToast('Balasan terkirim ke '+u+'!');}
async function loadAdminProducts(){let r=await fetch('/api/products');let list=await r.json();document.getElementById('adminProducts').innerHTML=list.map(x=>`<div class="order"><img src="${x.img}" style="width:60px;height:60px;object-fit:cover;border-radius:8px"><b>${x.n}</b> - Rp ${x.p.toLocaleString('id-ID')} - Stok: ${x.stok} - ${x.cat} ${isNgacak(x.img)?'<span class="badge" style="background:#ff7a00">FOTO NGACAK!</span>':'<span class="badge" style="background:#22c55e">FOTO OK ✅</span>'}<br><button class="btn2" onclick="editProduct(${x.id})">Ubah Harga</button> <button class="btn2" style="background:#22c55e" onclick="pickFotoGaleri(${x.id})">📸 Ganti Foto dari Album - CUMAN LU!</button> <button class="btn2" onclick="toggleStok(${x.id})">${x.stok=='Ready'?'Set Habis':'Set Ready'}</button><br><button class="btn2" style="background:#dc3545;margin-top:6px" onclick="deleteProduct(${x.id})">Hapus</button></div>`).join('');}
function pickFotoGaleri(id,fromFix){currentEditId=id;document.getElementById('hiddenFotoInput').click();}
document.getElementById('hiddenFotoInput').addEventListener('change',function(e){let file=e.target.files[0];if(!file)return;let reader=new FileReader();reader.onload=function(ev){gantiFotoProduk(currentEditId,ev.target.result)};reader.readAsDataURL(file);e.target.value='';});
async function gantiFotoProduk(id,base64){await fetch('/api/admin/product_edit_foto',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({pass:adminPass,id:id,img:base64})});showToast('✅ Foto berhasil diganti dari album!');loadProducts();loadAdminProducts();if(fixMode){bukaPerbaikiFoto();}}
document.getElementById('pFotoFile').addEventListener('change',function(e){let file=e.target.files[0];if(!file)return;let reader=new FileReader();reader.onload=function(ev){let img=document.getElementById('pFotoPreview');img.src=ev.target.result;img.style.display='block';img.dataset.base64=ev.target.result;};reader.readAsDataURL(file);});
async function addProduct(){let n=document.getElementById('pNama').value.trim(),p=document.getElementById('pHarga').value,desc=document.getElementById('pDesc').value.trim();let f=document.getElementById('pFotoPreview').dataset.base64||'';let kat=document.getElementById('pKategori').value;if(!n||!p)return showToast('Isi nama + harga!');if(!f)return showToast('Pilih foto dari album dulu!');await fetch('/api/admin/product_add',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({pass:adminPass,n:n,p:parseInt(p),img:f,desc:desc,kategori:kat})});showToast('✅ Produk ditambah ke '+kat+'!');document.getElementById('pNama').value='';document.getElementById('pHarga').value='';document.getElementById('pDesc').value='';document.getElementById('pFotoPreview').style.display='none';loadProducts();loadAdminProducts();}
async function editProduct(id){let h=prompt('Harga baru:');if(!h)return;await fetch('/api/admin/product_edit',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({pass:adminPass,id:id,p:parseInt(h)})});showToast('Harga diubah!');loadProducts();loadAdminProducts();}
async function toggleStok(id){await fetch('/api/admin/product_stok',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({pass:adminPass,id:id})});loadProducts();loadAdminProducts();}
async function deleteProduct(id){if(!confirm('Hapus produk ini?'))return;await fetch('/api/admin/product_delete',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({pass:adminPass,id:id})});loadProducts();loadAdminProducts();}
async function loadAdmin(){let r=await fetch('/api/admin_orders?pass='+adminPass);let list=await r.json();if(list.error)return;let total=list.length;let omset=list.reduce((a,b)=>a+(b.totalBayar||b.total||0),0);document.getElementById('statOrder').innerText=total;document.getElementById('statOmset').innerText='Rp '+omset.toLocaleString('id-ID');document.getElementById('adminList').innerHTML=list.length?list.map(o=>`<div class="order"><b>${o.id}</b> - ${o.user} - ${statusHtml(o.status)}<br>${o.items.map(x=>x.n).join(', ')} - Rp ${(o.totalBayar||o.total).toLocaleString('id-ID')} via ${o.metodeBayar||'-'}<br>Target: ${o.alamat}<br>${o.bukti?'<img src="'+o.bukti+'" style="width:100%;max-height:180px;object-fit:contain;margin:8px 0;border-radius:8px"><br><b>Bukti Ada ✅</b>':'<b style="color:red">Belum Ada Bukti!</b>'}<br><button class="btn2" onclick="setStatus('${o.id}','Diproses oleh Admin')">Diproses</button> <button class="btn2" onclick="setStatus('${o.id}','Dikirim')">Dikirim</button> <button class="btn2" onclick="setStatus('${o.id}','Selesai')">Selesai</button></div>`).join(''):'Belum ada pesanan';}
async function setStatus(id,status){await fetch('/api/admin/update',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({pass:adminPass,id:id,status:status})});showToast('Status '+id+' jadi: '+status);loadAdmin();}
loadProducts();
</script></body></html>"""
@app.route("/api/products")
def get_products(): return jsonify(PRODUCTS)
@app.route("/api/track")
def track():
    oid=request.args.get("id","").upper()
    if oid in ORDERS: return jsonify(ORDERS[oid])
    return jsonify({"error":"not found"})
@app.route("/api/chat")
def get_chat():
    u=request.args.get("user",""); return jsonify(CHATS.get(u,[]))
@app.route("/api/chat/send", methods=["POST"])
def chat_send():
    d=request.get_json(); u=d.get("user","Guest"); txt=d.get("text","").strip()
    if not txt: return jsonify({"ok":False})
    if u not in CHATS: CHATS[u]=[]
    CHATS[u].append({"from":"user","text":txt,"waktu":time.strftime("%H:%M"),"need_admin":False})
    low=txt.lower()
    need_admin = any(k in low for k in ["hubungkan","admin","manusia","orang","cs asli","chat admin","mau admin","panggil admin","operator"])
    reply=bot_reply(txt,u)
    CHATS[u].append({"from":"bot","text":reply,"waktu":time.strftime("%H:%M"),"need_admin":need_admin})
    if need_admin:
        for m in CHATS[u]: m["need_admin"]=True
    save(); return jsonify({"ok":True,"reply":reply,"need_admin":need_admin})
@app.route("/api/admin/chats")
def admin_chats():
    if request.args.get("pass")!=ADMIN_PASSWORD: return jsonify({"error":"unauthorized"})
    return jsonify(CHATS)
@app.route("/api/admin/chat_reply", methods=["POST"])
def admin_chat_reply():
    d=request.get_json()
    if d.get("pass")!=ADMIN_PASSWORD: return jsonify({"ok":False})
    u=d.get("user"); txt=d.get("text","")
    if u not in CHATS: CHATS[u]=[]
    CHATS[u].append({"from":"admin","text":txt,"waktu":time.strftime("%H:%M"),"need_admin":False})
    for m in CHATS[u]: m["need_admin"]=False
    save(); return jsonify({"ok":True})
@app.route("/api/order", methods=["POST"])
def create_order():
    d=request.get_json(); oid="BH-"+str(random.randint(10000,99999))
    total=sum(x.get("p",0) for x in d.get("items",[]))
    bayar=d.get("totalBayar", total)
    ORDERS[oid]={"id":oid,"user":d.get("user"),"items":d.get("items",[]),"total":total,"totalBayar":bayar,"diskon":d.get("diskon",False),"diskonKode":d.get("diskonKode",""),"diskonPersen":d.get("diskonPersen",0),"alamat":d.get("alamat"),"metodeBayar":d.get("metodeBayar","DANA"),"bukti":d.get("bukti",""),"status":"Menunggu Konfirmasi","waktu":time.strftime("%d %b %H:%M")}
    save(); return jsonify({"id":oid})
@app.route("/api/my_orders")
def my_orders():
    u=request.args.get("user"); return jsonify([o for o in ORDERS.values() if o["user"]==u][::-1])
@app.route("/api/admin_orders")
def admin_orders():
    if request.args.get("pass")!=ADMIN_PASSWORD: return jsonify({"error":"unauthorized"})
    return jsonify(list(ORDERS.values())[::-1])
@app.route("/api/admin/check", methods=["POST"])
def admin_check(): return jsonify({"ok": request.get_json().get("pass")==ADMIN_PASSWORD})
@app.route("/api/admin/update", methods=["POST"])
def update():
    d=request.get_json()
    if d.get("pass")!=ADMIN_PASSWORD: return jsonify({"ok":False})
    if d.get("id") in ORDERS: ORDERS[d["id"]]["status"]=d.get("status"); save()
    return jsonify({"ok":True})
@app.route("/api/admin/product_add", methods=["POST"])
def p_add():
    d=request.get_json()
    if d.get("pass")!=ADMIN_PASSWORD: return jsonify({"ok":False})
    nid=max([x["id"] for x in PRODUCTS], default=0)+1
    img=d.get("img") or "https://cdn-icons-png.flaticon.com/512/159/159604.png"
    kat=d.get("kategori","game")
    nlow=d.get("n","").lower()
    if kat=="sosmed":
        if "instagram" in nlow: cat="Instagram"
        elif "like" in nlow: cat="Like"
        elif "views" in nlow: cat="Views"
        else: cat="TikTok"
    elif kat=="akun": cat="Akun Game"
    else:
        if "mobile legends" in nlow or " ml " in nlow: cat="Mobile Legends"
        elif "pubg" in nlow or " uc " in nlow: cat="PUBG"
        elif "robux" in nlow or "roblox" in nlow: cat="Roblox"
        elif "genshin" in nlow: cat="Genshin"
        elif "valorant" in nlow: cat="Valorant"
        else: cat="Free Fire"
    PRODUCTS.append({"id":nid,"n":d.get("n"),"p":d.get("p"),"img":img,"terjual":0,"cat":cat,"stok":"Ready","desc":d.get("desc","Produk original Pangeran Store.")}); save()
    return jsonify({"ok":True})
@app.route("/api/admin/product_edit", methods=["POST"])
def p_edit():
    d=request.get_json()
    if d.get("pass")!=ADMIN_PASSWORD: return jsonify({"ok":False})
    for x in PRODUCTS:
        if x["id"]==d.get("id"): x["p"]=d.get("p")
    save(); return jsonify({"ok":True})
@app.route("/api/admin/product_stok", methods=["POST"])
def p_stok():
    d=request.get_json()
    if d.get("pass")!=ADMIN_PASSWORD: return jsonify({"ok":False})
    for x in PRODUCTS:
        if x["id"]==d.get("id"): x["stok"]="Habis" if x.get("stok")=="Ready" else "Ready"
    save(); return jsonify({"ok":True})
@app.route("/api/admin/product_edit_foto", methods=["POST"])
def p_edit_foto():
    d=request.get_json()
    if d.get("pass")!=ADMIN_PASSWORD: return jsonify({"ok":False})
    for x in PRODUCTS:
        if x["id"]==d.get("id"): x["img"]=d.get("img")
    save(); return jsonify({"ok":True})
@app.route("/api/admin/product_delete", methods=["POST"])
def p_del():
    d=request.get_json()
    if d.get("pass")!=ADMIN_PASSWORD: return jsonify({"ok":False})
    global PRODUCTS; PRODUCTS=[x for x in PRODUCTS if x["id"]!=d.get("id")]; save()
    return jsonify({"ok":True})
@app.route("/api/admin/upload_profil", methods=["POST"])
def upload_profil():
    d=request.get_json()
    if d.get("pass")!=ADMIN_PASSWORD: return jsonify({"ok":False})
    img=d.get("img","")
    if img.startswith("data:image"):
        import base64
        try:
            header, data = img.split(",",1)
            with open("admin.jpg","wb") as f: f.write(base64.b64decode(data))
            return jsonify({"ok":True})
        except Exception as e: return jsonify({"ok":False,"error":str(e)})
    return jsonify({"ok":False})
@app.route("/admin.jpg")
def photo():
    if os.path.exists("admin.jpg"): return send_file("admin.jpg")
    return "foto tidak ditemukan",404
if __name__=="__main__":
    import os
    port=int(os.environ.get("PORT",5000))
    app.run(host="0.0.0.0", port=port)
