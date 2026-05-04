# ⚡ ChainSplit - Quick Start Guide

## 📦 What You Have

You have all the files needed for a complete Streamlit blockchain expense-sharing app:

```
chainsplit/
├── chainsplit_app.py       ← Main app (UI, logic, features)
├── requirements.txt        ← Python dependencies
├── README.md              ← Full documentation
├── DEPLOYMENT.md          ← Step-by-step deployment guide
├── .gitignore            ← Git ignore rules
└── .streamlit/
    └── config.toml        ← Theme configuration
```

---

## 🚀 3-Step Deployment (5 minutes)

### Step 1: Create GitHub Repository
1. Go to https://github.com/new
2. Name: `chainsplit`
3. Public repository
4. Click "Create repository"

### Step 2: Upload Files
```bash
# Download the chainsplit folder
# Open terminal in the chainsplit folder

git init
git add .
git commit -m "ChainSplit v1.0"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/chainsplit.git
git push -u origin main
```

### Step 3: Deploy on Streamlit
1. Go to https://share.streamlit.io
2. Sign in with GitHub
3. Click "New app"
4. Select repository: `YOUR_USERNAME/chainsplit`
5. Main file: `chainsplit_app.py`
6. Click "Deploy"
7. Wait 2-3 minutes
8. Your app is live! 🎉

---

## 💻 Test Locally First (Optional)

Before deploying, test on your computer:

```bash
# Install Python 3.8+ if needed
# Open terminal in chainsplit folder

pip install -r requirements.txt
streamlit run chainsplit_app.py
```

Opens at: http://localhost:8501

---

## 🎯 What the App Does

### Features:
✅ **Wallet Connection** - Simulated MetaMask connection  
✅ **Group Management** - Create expense groups  
✅ **Add Expenses** - Track shared expenses  
✅ **Smart Balances** - Automatic debt calculation  
✅ **Settlement** - Mock blockchain payments  
✅ **Transaction History** - View all expenses  
✅ **IPFS Receipts** - Simulated decentralized storage  

### Design:
- Cyber-futuristic theme (dark + neon green)
- Custom fonts (Syne + Space Mono)
- Glassmorphism cards
- Blockchain-inspired UI

---

## 🎓 For Your Presentation

### Demo Script (5 minutes):

1. **Show Live URL** → `https://yourapp.streamlit.app`
2. **Connect Wallet** → Use test address: `0x742d35Cc6634C0532925a3b844Bc9e7595f0bEb`
3. **Create Group** → "NEOMA Fintech Class"
4. **Add Expense** → "Group Dinner - $240, 4 people"
5. **Dashboard** → Show balances (you owe $60)
6. **Settle** → Click button, show transaction hash
7. **History** → Show blockchain record

### Key Points to Mention:
- ✅ "This is a working prototype"
- ✅ "Simulates blockchain transactions (testnet ready)"
- ✅ "For production: connect real Web3, deploy smart contracts"
- ✅ "Built with Streamlit (Python) for rapid prototyping"

---

## 🐛 Troubleshooting

**App won't start locally?**
```bash
pip install --upgrade streamlit pandas
```

**Can't find repository on Streamlit Cloud?**
- Make sure repository is PUBLIC
- Re-authenticate with GitHub

**Theme not showing?**
- Verify `.streamlit/config.toml` exists
- Push to GitHub again

---

## 📸 Need Screenshots?

Take screenshots of:
1. Landing page (before wallet connection)
2. My Groups tab (with a group created)
3. Add Expense form (filled out)
4. Dashboard (showing balances)
5. Transaction history

Use these if internet fails during presentation!

---

## ✅ Pre-Presentation Checklist

- [ ] App deployed and live
- [ ] Tested all features work
- [ ] Live URL saved/bookmarked
- [ ] Screenshots taken as backup
- [ ] Team knows demo flow
- [ ] Laptop charged
- [ ] Backup plan ready

---

## 🆘 Emergency Backup Plan

If deployment fails:

1. **Run locally instead**:
   ```bash
   streamlit run chainsplit_app.py
   ```

2. **Show screenshots** + explain features

3. **Share GitHub repo** to show code

---

## 📚 Full Documentation

- **README.md** → Project overview, features, tech stack
- **DEPLOYMENT.md** → Detailed deployment instructions
- **chainsplit_app.py** → Commented code (read it!)

---

## 🎉 You're Ready!

This is a complete, working prototype that demonstrates:
- ✅ Blockchain/fintech concepts
- ✅ Product thinking (PRD)
- ✅ Technical execution
- ✅ UX design

**Remember**: Focus on explaining your vision and approach. The prototype doesn't need to be perfect—it's about demonstrating understanding!

---

**Questions?** Check DEPLOYMENT.md for detailed help.

**Good luck with your presentation! 🚀⛓️**
