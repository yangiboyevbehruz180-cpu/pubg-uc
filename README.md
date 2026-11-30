# 🎮 UC STORE — PUBG UC • Stars • Premium • Keyslar

To'liq Telegram Mini App do'kon: PUBG UC, Telegram Stars, Telegram Premium va interaktiv **Keys Opening Roulette**!

## 📁 Fayllar
| Fayl | Tushuntirish |
|------|--------------|
| `miniapp/index.html` | **Bitta faylda to'liq sayt** — Tailwind CDN + Vanilla JS |
| `bot/bot.py` | Telegram bot (`/start` → Mini App tugmasi) |

## ✨ Sayt imkoniyatlari (hammasi o'zbek tilida)
- 🎨 **Cyber-Gaming Dark Mode** (`#0B0E14` fon, neon oltin `#F59E0B`, neon ko'k `#0088CC`)
- 📱 **Mobile-first**, Telegram Mini App / WebView uchun optimizatsiya
- 🔥 **PUBG UC bo'limi**: Player ID kiritish + "Tekshirish" (mock nickname), 6 xil paket
- ⭐ **Telegram Stars**: 5 paket + **custom slider** (50–1000 Stars)
- ✨ **Telegram Premium**: 1/3/6/12 oy, chegirma belgilari bilan
- 🎁 **UC Keyslar (Roulette)**: 3 xil keys (Bronza/Oltin/Mifik), CS:GO uslubida gorizontal aylanish animatsiyasi, WebAudio "tick" ovozi
  - 10 ta PUBG quroli: M416 Glacier (8100 UC), AKM Glacier (6000), AWM Godzilla (5000), M762 Unicorn (3850), UMP45 Emp (1800), Scar-L (1800), Groza Eventide (1500), Kar98K Kukulkan (660), Vector Blood Tooth (325), DP-28 Enigmatic (60)
  - Har birining drop foizi, UC qiymati, rarity ranglari
  - Yutgan qurolni: **"🪙 UC sifatida yechib olish"** yoki **"💰 Sayt balansiga sotish"**
- 👤 **Profil**: balans, buyurtmalar tarixi, admin bilan bog'lanish
- 💳 **Balans to'ldirish**: Click / Payme / Uzcard / Humo / Balans
- 🛒 **Xarid modali**: to'lov usulini tanlash + tasdiqlash → admin botga xabar

## 🔗 LINK QAYERDAN QO'YILADI?
1. [Netlify Drop](https://app.netlify.com/drop) — `miniapp/index.html` ni sudrab tashlang → https link
2. Yoki GitHub Pages: repo → Settings → Pages → main → Save

## 🤖 BOT SOZLASH
`bot/bot.py` ichida:
- `BOT_TOKEN` → @BotFather'dan
- `ADMIN_ID` → @userinfobot'dan
- `MINI_APP_LINK_BU_YERGA` (3 joyda) → sizning Netlify linkiga

## ▶️ Ishga tushirish
```bash
pip install pyTelegramBotAPI
python bot/bot.py
```

## 🚀 User Flow
1. User `/start` bosadi → "🚀 Mini Appga kirish" tugmasi chiqadi
2. Sayt ochiladi → 4 bo'lim: UC / Stars-Premium / Keyslar / Profil
3. Keys ochildi → qurol yutdi → UC yoki balansga
4. Har bir buyurtma admin botga JSON xabar sifatida keladi
 