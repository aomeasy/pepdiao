# แป๊บเดียว (PepDiao) — เว็บร้านส่วนขยาย Chrome

เว็บ HTML ล้วน ไม่ต้องติดตั้งอะไร เปิด `index.html` ดูในเบราว์เซอร์ได้เลย

## โครงสร้าง
```
index.html              หน้าแรก
work/ products/ services/ guide/ faq/ contact/
products/clip-poster-helper/    หน้ารายละเอียดสินค้า
privacy/ terms/ refund/ changelog/
assets/style.css  assets/app.js
images/                  logo.png  favicon.png  og-image.png  ภาพสินค้า
sitemap.xml  robots.txt  404.html
tools/build.py           (ไม่บังคับ) ตัวสร้างหน้าทั้งหมดจากข้อมูลชุดเดียว
```

## ก่อนเผยแพร่ (ต้องทำ)
1. วางโลโก้ของคุณทับ `images/logo.png` (แนวนอน สูงประมาณ 80px ขึ้นไป พื้นโปร่งใส) และ `images/favicon.png` (สี่เหลี่ยมจัตุรัส 256x256)
2. เปลี่ยน `images/og-image.png` (1200x630) เป็นภาพแชร์ของคุณ
3. แก้ข้อความที่อยู่ใน [ ] ในหน้า privacy / terms / refund ให้เป็นข้อมูลจริง แล้วลบวงเล็บออก
4. แก้ราคา อีเมล LINE Facebook ให้เป็นของจริง (ดูหัวไฟล์ `tools/build.py`)
5. เมื่อมีลิงก์ Chrome Web Store ให้ใส่ที่ `CWS_URL`
6. เปลี่ยน `https://pepdiao.com` ใน `tools/build.py`, `sitemap.xml`, `robots.txt` เป็นโดเมนจริง

## วิธีแก้ข้อมูลแล้วสร้างหน้าใหม่
แก้ส่วน "ตั้งค่าเว็บ" บนสุดของ `tools/build.py` แล้วรัน
```
python3 tools/build.py
```
(รอบแรกที่รัน ถ้ามี `images/logo.png` อยู่แล้วจะไม่ถูกเขียนทับ)

## อัปขึ้น GitHub
1. สร้าง repository ใหม่ที่ github.com (ชื่อเช่น `pepdiao-site`)
2. กด Add file > Upload files ลากไฟล์และโฟลเดอร์ **ที่อยู่ข้างใน** `pepdiao-site` ทั้งหมดเข้าไป แล้วกด Commit
3. หรือใช้ git: `git init && git add . && git commit -m "first" && git branch -M main && git remote add origin <URL> && git push -u origin main`

## เผยแพร่เว็บ
- ระวัง: GitHub Pages ไม่อนุญาตให้ใช้โฮสต์เว็บที่มีเป้าหมายหลักเป็นการขายหรือรับชำระเงิน ถ้าจะขายจริงให้ใช้ Cloudflare Pages หรือเจ้าอื่น (เชื่อมกับ repo นี้ได้ ตรวจเงื่อนไขของเจ้าที่เลือกก่อน)
- Cloudflare Pages: เชื่อม repo > Build command เว้นว่าง > Output directory ใส่ `/`
