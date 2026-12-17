<div align="center">

# SAIDAKMAL BOT

### Telegram ichida Mini App’ni ochuvchi kichik bot

![Python](https://img.shields.io/badge/Python-3.12%2B-3776AB?logo=python&logoColor=white)
![aiogram](https://img.shields.io/badge/aiogram-3-26A5E4?logo=telegram&logoColor=white)
![Mode](https://img.shields.io/badge/Mode-long_polling-1EB53A)

[@SaidakmalHisobotBot](https://t.me/SaidakmalHisobotBot) · [Dasturchi](https://t.me/ismoillooff)

</div>

---

## 📖 Loyiha haqida

Saidakmal bot `/start` buyrug‘iga salomlashish va HTTPS Web App tugmasi bilan javob beradi. Tugma sozlangan Mini App manzilini Telegram ichida ochadi.

Repo faqat ushbu kirish botining kodini saqlaydi. Unga bog‘langan yopiq arxiv, audio yozuvlar, transkriptlar, hisob-kitob ma’lumotlari va veb-ilova bu public repoga kiritilmagan.

## 🧭 Mundarija

- [Oqim va tuzilma](#-oqim-va-tuzilma)
- [O‘rnatish](#-ornatish)
- [Muhit](#️-muhit)
- [Production](#-production)
- [Tekshiruv](#-tekshiruv)
- [Aloqa](#-dasturchi)

## 🔄 Oqim va tuzilma

```text
/start ──> aiogram handler ──> InlineKeyboardButton / WebAppInfo
                                      └─> WEBAPP_URL
```

```text
bot.py             Handler va polling entry
requirements.txt   aiogram va dotenv dependencylari
.env.example       Token va Mini App manzili
deploy/            systemd unit va monitoring manifesti
```

Bot alohida port va o‘z DB’sini talab qilmaydi. Foydalanuvchi autentifikatsiyasi yoki arxivga ruxsat tekshiruvi Web App’ning o‘z tizimida bajarilishi kerak; bot tugmasi bunday ruxsatni bermaydi.

## 🚀 O‘rnatish

```bash
git clone https://github.com/ismoillooff/Saidakmal-Bot.git
cd Saidakmal-Bot
python3 -m venv venv
./venv/bin/pip install -r requirements.txt
cp .env.example .env
chmod 600 .env
# O‘zingizning BOT_TOKEN va HTTPS WEBAPP_URL qiymatlarini kiriting
./venv/bin/python bot.py
```

## ⚙️ Muhit

| O‘zgaruvchi | Vazifa |
|---|---|
| `BOT_TOKEN` | BotFather bergan token; majburiy |
| `WEBAPP_URL` | Mini App HTTPS manzili; standart loyiha hosti kodda ko‘rsatilgan |

Haqiqiy token `.env` ichida saqlanadi. Misol faylda qiymat bo‘sh. Bitta token bilan bir paytda bir nechta polling nusxasi ishlatilmaydi.

## 🌍 Production

Amaldagi unit nomi `saidakmal-bot.service`. `deploy/` shablonidagi yo‘llarni moslab, unitni systemd katalogiga o‘rnating:

```bash
sudo systemctl daemon-reload
sudo systemctl enable --now saidakmal-bot.service
sudo journalctl -u saidakmal-bot.service -f
```

`deploy/status-manifest.json` monitoring registriga qo‘shish uchun namuna beradi. Uning mavjudligi monitoring avtomatik sozlanganini bildirmaydi.

## 🧪 Tekshiruv

```bash
python3 -m py_compile bot.py
```

Alohida test botida `/start` va Web App tugmasini tekshiring. Repo uchun boshqa xabarlarga javob, to‘lov, ma’lumot eksporti yoki arxiv boshqaruvi funksiyalari e’lon qilinmaydi — ular bu bot kodining vazifasi emas.

## 🤝 Dasturchi

**Hayotbek Ismoilov — Ismoillooff** · [Telegram](https://t.me/ismoillooff) · [Portfolio](https://ismoillooff.uz/uz) · [GitHub](https://github.com/ismoillooff) · [Instagram](https://instagram.com/ismoillooff)

Kod va loyiha materiallaridan foydalanish shartlarini muallif bilan kelishing. Public manbada shaxsiy arxivlar va foydalanuvchi ma’lumotlari saqlanmaydi.
