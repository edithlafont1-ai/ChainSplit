# ChainSplit Deployment Guide

## 🚀 Complete Deployment Instructions

This guide will walk you through deploying ChainSplit to Streamlit Cloud from start to finish.

---

## Step 1: Prepare Your GitHub Repository

### 1.1 Create a New Repository on GitHub

1. Go to [GitHub](https://github.com)
2. Click the **"+"** icon in the top right
3. Select **"New repository"**
4. Repository settings:
   - **Name**: `chainsplit` (or your preferred name)
   - **Description**: "Decentralized expense sharing on blockchain"
   - **Visibility**: Public (required for free Streamlit deployment)
   - ✅ Check "Add a README file" (optional, we have our own)
   - **License**: MIT License (recommended)
5. Click **"Create repository"**

### 1.2 Clone the Repository to Your Computer

```bash
# Clone your new repository
git clone https://github.com/YOUR_USERNAME/chainsplit.git
cd chainsplit
```

---

## Step 2: Add Project Files

Copy these files to your repository folder:

```
chainsplit/
├── chainsplit_app.py       # Main application
├── requirements.txt        # Python dependencies
├── README.md              # Documentation
├── .gitignore            # Git ignore rules
├── .streamlit/           # Streamlit configuration
│   └── config.toml
└── DEPLOYMENT.md         # This file
```

### File Checklist:
- [ ] `chainsplit_app.py` - Main Streamlit app
- [ ] `requirements.txt` - Dependencies list
- [ ] `README.md` - Project documentation
- [ ] `.gitignore` - Git ignore file
- [ ] `.streamlit/config.toml` - Theme settings

---

## Step 3: Push to GitHub

```bash
# Navigate to your project folder
cd chainsplit

# Initialize git (if not already done)
git init

# Add all files
git add .

# Commit changes
git commit -m "Initial commit: ChainSplit v1.0"

# Add remote (replace YOUR_USERNAME)
git remote add origin https://github.com/YOUR_USERNAME/chainsplit.git

# Push to GitHub
git branch -M main
git push -u origin main
```

**Verify**: Check GitHub - all files should now be visible in your repository.

---

## Step 4: Deploy to Streamlit Cloud

### 4.1 Sign Up / Sign In

1. Go to [share.streamlit.io](https://share.streamlit.io)
2. Click **"Sign in with GitHub"**
3. Authorize Streamlit to access your GitHub account

### 4.2 Deploy Your App

1. Once signed in, click **"New app"**
2. Fill in the deployment form:
   - **Repository**: Select `YOUR_USERNAME/chainsplit`
   - **Branch**: `main`
   - **Main file path**: `chainsplit_app.py`
   - **App URL**: Choose a custom URL like `chainsplit-yourname` (or auto-generate)
3. Click **"Deploy!"**

### 4.3 Wait for Deployment

- Streamlit Cloud will:
  1. Clone your repository
  2. Install dependencies from `requirements.txt`
  3. Launch your app
  4. Assign a URL (e.g., `https://chainsplit-yourname.streamlit.app`)

- **Deployment time**: Usually 2-5 minutes

---

## Step 5: Access Your Live App

Once deployment completes:

1. Your app URL will be: `https://[your-app-name].streamlit.app`
2. Click the link to open your live ChainSplit app
3. Share the URL with your team or professor!

---

## 🔧 Troubleshooting

### Issue: "Module not found" error

**Solution**: Check `requirements.txt` includes all dependencies:
```txt
streamlit==1.31.0
pandas==2.1.4
```

Then update:
```bash
git add requirements.txt
git commit -m "Fix dependencies"
git push
```

Streamlit Cloud will auto-redeploy.

### Issue: App won't load / blank page

**Solution**: Check the Streamlit Cloud logs:
1. Go to your app dashboard on Streamlit Cloud
2. Click "Manage app"
3. View logs for error messages

Common fixes:
- Ensure `chainsplit_app.py` has no syntax errors
- Check file paths are correct
- Verify all imports are in `requirements.txt`

### Issue: Theme not applying

**Solution**: Ensure `.streamlit/config.toml` is in your repository:
```bash
git add .streamlit/config.toml
git commit -m "Add theme configuration"
git push
```

---

## 🎓 For Your Presentation

### Recommended Demo Flow:

1. **Show the live URL** on the projector
2. **Connect wallet** with a test address
3. **Create a group** named after your class (e.g., "NEOMA Fintech Class")
4. **Add an expense** (e.g., "Group Dinner - $240 split 4 ways")
5. **Show dashboard** with calculated balances
6. **Execute settlement** and show mock transaction hash
7. **Open Polygonscan link** (testnet explorer)

### Presentation Tips:

✅ **DO**:
- Have the live URL bookmarked
- Test everything before presenting
- Prepare backup screenshots in case of internet issues
- Explain it's a prototype (not connected to real blockchain yet)

❌ **DON'T**:
- Assume wifi will work perfectly
- Skip testing beforehand
- Apologize excessively for prototype limitations

---

## ✅ Deployment Checklist

Before your presentation:

- [ ] App deployed successfully on Streamlit Cloud
- [ ] Live URL accessible and working
- [ ] All features tested (wallet, groups, expenses, dashboard)
- [ ] Theme/styling displays correctly
- [ ] No Python errors in logs
- [ ] README.md has your team information
- [ ] GitHub repository is public and well-documented
- [ ] Screenshots taken as backup
- [ ] Demo script prepared
- [ ] Team knows who presents which section

---

**Questions?** Review the README.md or check Streamlit documentation.
