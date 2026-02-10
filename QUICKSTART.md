# 🚀 Quick Start Guide

## Deploy in 5 Minutes

### Step 1: Create GitHub Repo (1 min)
1. Go to https://github.com/new
2. Name: `blackjack-premium`
3. Public ✅
4. Create repository

### Step 2: Push Code (1 min)
```bash
cd blackjack-premium
git remote add origin https://github.com/signalizepro-dot/blackjack-premium.git
git push -u origin main
```

Enter your GitHub credentials when prompted.

### Step 3: Enable GitHub Pages (1 min)
1. Repo Settings → Pages (sidebar)
2. Source: Branch `main`, folder `/root`
3. Save
4. Wait 2-3 minutes

Your URL: `https://signalizepro-dot.github.io/blackjack-premium/`

### Step 4: Configure Bot (2 min)

**Quick API Method:**
```bash
curl -X POST \
  "https://api.telegram.org/bot8017770772:AAFLwQyBiya0X8lFjZoAug54oBKS9fgwjYE/setChatMenuButton" \
  -H "Content-Type: application/json" \
  -d '{"menu_button":{"type":"web_app","text":"🎰 Play Blackjack","web_app":{"url":"https://signalizepro-dot.github.io/blackjack-premium/"}}}'
```

**Or via BotFather:**
- `/mybots` → Select bot → Edit Bot Settings → Menu Button
- URL: `https://signalizepro-dot.github.io/blackjack-premium/`

### Step 5: Test
1. Open Telegram
2. Find your bot
3. Click menu button (bottom-left)
4. Play! 🎰

---

## Optional: Add Profile Picture

1. Open `bot-profile-generator.html` in browser
2. Screenshot the circle (512x512)
3. BotFather: `/mybots` → Edit Botpic → Upload

---

## Need Help?

See full instructions in `DEPLOYMENT.md`

**Bot Token:** `8017770772:AAFLwQyBiya0X8lFjZoAug54oBKS9fgwjYE`
