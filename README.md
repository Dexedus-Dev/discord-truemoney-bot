# Discord TrueMoney Voucher Bot 🆓

**discord-truemoney-bot.py** — บอท Discord สำหรับตรวจจับลิงก์ TrueMoney Voucher และเรียกฟังก์ชัน redeem

## ⚙️ ฟีเจอร์หลัก
- ฟังข้อความ Discord แบบเรียลไทม์
- ตรวจจับลิงก์ TrueMoney Voucher (`https://gift.truemoney.com/campaign/?v=...`)
- เรียกฟังก์ชัน `redeem_voucher` อัตโนมัติ
- แสดงผลลัพธ์การ redeem พร้อม HTTP Status และ Response

## 🚀 วิธีใช้งาน
1. ติดตั้ง dependencies:
   ```bash
   pip install curl-cffi websocket-client
   ```
2. แก้ไขไฟล์ `discord-truemoney-bot.py`:
   - ใส่เบอร์มือถือในตัวแปร `phone`
   - ใส่ Discord token ในตัวแปร `token`
3. รันบอท:
   ```bash
   python discord-truemoney-bot.py
   ```

## ⚠️ คำเตือน
- บอทนี้ **ดักลิงก์และเรียก redeem อัตโนมัติเท่านั้น**  
- **โปรดใช้อย่างรับผิดชอบ** และไม่ควรใช้เพื่อสแปมหรือฝ่าฝืนกฎของเว็บไซต์/Discord  
- ต้องมีการตั้งค่าเบอร์มือถือและ Token ถูกต้อง  

## 🌟 การสนับสนุน / พัฒนา
- ⭐ Star, Fork, และส่ง Pull Request ได้  
- แจ้งบั๊ก หรือเสนอฟีเจอร์ใหม่ผ่าน Issues
