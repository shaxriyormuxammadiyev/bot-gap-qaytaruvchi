
# 🔄 Telegram Echo Bot

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge&logo=python)
![aiogram](https://img.shields.io/badge/aiogram-3.x-green?style=for-the-badge&logo=telegram)
![License](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)

Foydalanuvchi tomonidan yuborilgan har qanday matn, rasm, video, audio yoki hujjatlarni asliga mos ravishda o'ziga qaytarib yuboruvchi (echo) asinxron Telegram boti.

---

## 📌 Asosiy Imkoniyatlar

* 💬 **Matnli xabarlar:** Yuborilgan barcha matnlarni darhol aks ettirish.
* 🖼 **Media fayllar:** Rasm, video, stiker, ovozli xabar (voice) va hujjatlarni asl holatida qaytarish.
* 🚀 **Yuqori tezlik:** Asinxron `aiogram 3.x` frameworki hisobiga tezkor va parallel ishlov berish.
* 🛡 **Xatoliklarga chidamlilik:** Noto'g'ri so'rovlar va kutilmagan holatlarni (exception handling) to'g'ri ushlab qolish.

---

## 🛠 Texnologiyalar Steki

* **Til:** Python 3.10+
* **Framework:** [aiogram 3.x](https://docs.aiogram.dev/)
* **Environment variables:** python-dotenv

---

## 🚀 Loyihani Mahalliy (Local) Ishga Tushirish

### 1. Repozitoriyani klonlash
```bash
git clone [https://github.com/username/echo-bot.git](https://github.com/username/echo-bot.git)
cd echo-bot
2. Virtual muhitni yaratish va faollashtirish
Bash
# Linux/macOS
python3 -m venv venv
source venv/bin/activate

# Windows
python -m venv venv
venv\Scripts\activate
3. Kutubxonalarni o'rnatish
Bash
pip install -r requirements.txt
4. Muhit o'zgaruvchilarini sozlash (.env)
Loyiha ildizida .env faylini yarating va BotFather bergan tokenizni kiriting:

Kod parchasi
BOT_TOKEN=1234567890:ABCdefGHIjklMNOpqrsTUVwxyZ
5. Botni ishga tushirish
Bash
python main.py
📁 Loyiha Tuzilishi (Project Structure)
Plaintext
├── handlers/          # Xabarlarni ushlab oluvchi funksiyalar
│   ├── echo.py        # Echo mantiqiy qismi
│   └── start.py       # /start va /help buyruqlari
├── .env.example       # Na'muna env fayli
├── .gitignore         # Git e'tiborsiz qoldiradigan fayllar
├── config.py          # Sozlamalar va env o'zgaruvchilari
├── main.py            # Botni ishga tushiruvchi kirish nuqtasi
├── requirements.txt   # Kerakli paketlar ro'yxati
└── README.md
👨‍💻 Muallif
Shahriyor Muxammadiyev – Backend & AI Developer

📄 Litsenziya
Ushbu loyiha MIT License litsenziyasi ostida tarqatiladi.
