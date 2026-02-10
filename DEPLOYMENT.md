# Deployment Instructions

## 1. Create GitHub Repository

1. Go to https://github.com/new
2. Repository name: `blackjack-premium`
3. Make it **Public** (required for GitHub Pages)
4. Do NOT initialize with README (we already have one)
5. Click "Create repository"

## 2. Push Code to GitHub

From the `blackjack-premium` directory, run:

```bash
# Add GitHub credentials if needed
git config user.email "your-email@example.com"

# Push to GitHub (you'll be prompted for credentials)
git push -u origin main
```

If you don't have SSH keys set up, you may need to use a Personal Access Token:
- Go to https://github.com/settings/tokens
- Generate new token (classic)
- Select `repo` scope
- Use the token as your password when pushing

## 3. Enable GitHub Pages

1. Go to your repository: `https://github.com/signalizepro-dot/blackjack-premium`
2. Click **Settings** (top navigation)
3. Scroll down to **Pages** (left sidebar)
4. Under "Source", select:
   - Branch: `main`
   - Folder: `/ (root)`
5. Click **Save**
6. Wait 1-2 minutes for deployment
7. Your site will be live at: `https://signalizepro-dot.github.io/blackjack-premium/`

## 4. Configure Telegram Bot

### A. Set Bot Web App URL

Using BotFather:

```
/mybots
→ Select your bot (@ProfundedBlackjackBot or similar)
→ Edit Bot
→ Edit Bot Settings  
→ Menu Button
→ Configure menu button
→ Send the URL: https://signalizepro-dot.github.io/blackjack-premium/
```

### B. Set Bot Commands (Optional)

```
/setcommands
→ Select your bot
→ Send these commands:

start - Start playing blackjack
help - How to play
settings - Game settings
stats - View your statistics
```

### C. Bot Configuration via API

Or use the Telegram Bot API directly:

```bash
BOT_TOKEN="8017770772:AAFLwQyBiya0X8lFjZoAug54oBKS9fgwjYE"

# Set web app
curl -X POST "https://api.telegram.org/bot${BOT_TOKEN}/setChatMenuButton" \
  -H "Content-Type: application/json" \
  -d '{
    "menu_button": {
      "type": "web_app",
      "text": "🎰 Play Blackjack",
      "web_app": {
        "url": "https://signalizepro-dot.github.io/blackjack-premium/"
      }
    }
  }'
```

## 5. Create Bot Profile Picture

### Option A: Use Provided Image

1. Download `bot-profile.png` from this repo
2. Send to @BotFather:
   ```
   /mybots
   → Select your bot
   → Edit Bot
   → Edit Botpic
   → Upload bot-profile.png
   ```

### Option B: Create Custom Image

Create a 512x512 PNG with:
- Dark background (#0f1419)
- PROFUNDED logo with cyan/purple gradient
- Blackjack cards (Ace and King)
- Neon glow effects

Use tools like:
- Figma: https://figma.com
- Canva: https://canva.com
- DALL-E or Midjourney for AI generation

## 6. Test the Bot

1. Open Telegram
2. Search for your bot
3. Click the menu button (bottom-left)
4. The blackjack game should open in a web view
5. Test gameplay:
   - Place bets with chips
   - Deal cards
   - Hit, Stand, Double, Split
   - Check strategy hints
   - Open settings menu

## 7. Bot Description (Optional)

Set bot description and about text:

```
/setdescription
→ Select your bot
→ Send:

🎰 **Premium Blackjack by Profunded**

Experience casino-grade blackjack with:
• Stake.com-inspired dark felt table
• Professional card animations
• Basic strategy hints
• Customizable rules (1-8 decks)
• Realistic sound effects

Tap the menu button to start playing!
```

```
/setabouttext
→ Select your bot
→ Send:

Premium blackjack mini app with professional casino styling and strategy hints. Built by Profunded.
```

## 8. Production Checklist

- [ ] Repository is public
- [ ] GitHub Pages is enabled
- [ ] Site is accessible at the GitHub Pages URL
- [ ] Bot menu button points to correct URL
- [ ] Bot profile picture is set
- [ ] Test on mobile device
- [ ] Test in Telegram app (not just web)
- [ ] All game features work (bet, deal, hit, stand, double, split)
- [ ] Settings modal opens and saves preferences
- [ ] Strategy hints display correctly
- [ ] Sounds play (optional - may be muted by default)

## Troubleshooting

### Page Not Loading
- Check GitHub Pages is enabled
- Verify URL is exactly: `https://signalizepro-dot.github.io/blackjack-premium/`
- Wait a few minutes after enabling Pages

### Bot Button Not Working
- Make sure bot menu button is configured
- Try `/setmenubutton` in BotFather
- Restart Telegram app

### Telegram Web App Issues
- Check browser console for errors (Telegram Desktop)
- Verify `telegram-web-app.js` loads correctly
- Make sure site is served over HTTPS (GitHub Pages does this automatically)

---

**Need help?** Check Telegram Mini Apps documentation: https://core.telegram.org/bots/webapps
