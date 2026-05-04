# ChainSplit - Decentralized Expense Sharing

![ChainSplit Logo](https://via.placeholder.com/800x200/0a0e27/00ff88?text=ChainSplit)

> Split Expenses. Keep Trust Decentralized.

ChainSplit is a blockchain-based expense-sharing application that enables trustless, instant, and transparent expense tracking and settlements using smart contracts on Ethereum Layer 2 networks.

## 🌟 Features

- **🔒 Trustless** - Smart contracts enforce fairness automatically
- **⚡ Instant Settlements** - Pay debts in seconds with cryptocurrency
- **🌍 Global** - No borders, no currency conversion fees
- **📱 User-Friendly** - Clean, modern interface built with Streamlit
- **🔗 Blockchain-Verified** - All transactions recorded on-chain
- **💾 IPFS Storage** - Receipts stored permanently on decentralized storage

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- Git

### Local Development

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/chainsplit.git
cd chainsplit
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Run the app**
```bash
streamlit run chainsplit_app.py
```

4. **Open in browser**
The app will automatically open at `http://localhost:8501`

## 🌐 Deploy to Streamlit Cloud

### Option 1: Deploy via Streamlit Cloud UI

1. **Push to GitHub**
   - Create a new repository on GitHub
   - Push your code:
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git branch -M main
   git remote add origin https://github.com/yourusername/chainsplit.git
   git push -u origin main
   ```

2. **Deploy on Streamlit Cloud**
   - Go to [share.streamlit.io](https://share.streamlit.io)
   - Click "New app"
   - Select your repository: `yourusername/chainsplit`
   - Main file path: `chainsplit_app.py`
   - Click "Deploy"

### Option 2: Deploy via Command Line

```bash
# Install Streamlit CLI
pip install streamlit

# Login to Streamlit Cloud
streamlit cloud login

# Deploy
streamlit cloud deploy chainsplit_app.py
```

## 📁 Project Structure

```
chainsplit/
├── chainsplit_app.py      # Main Streamlit application
├── requirements.txt       # Python dependencies
├── README.md             # This file
├── .gitignore           # Git ignore rules
├── config.toml          # Streamlit configuration (optional)
└── smart_contracts/     # Future: Solidity contracts
    └── ExpenseTracker.sol
```

## 🎯 Usage Guide

### 1. Connect Your Wallet
- Click "Connect Wallet" in the sidebar
- Enter your Ethereum wallet address or ENS name
- Select your preferred network (Polygon Mumbai for testing)

### 2. Create an Expense Group
- Navigate to "My Groups" tab
- Click "Create New Group"
- Add group name and member addresses
- Submit to create on blockchain

### 3. Add Expenses
- Go to "Add Expense" tab
- Select the group
- Enter expense details (description, amount, category)
- Choose who paid and how to split
- Upload receipt (optional, stored on IPFS)
- Submit to blockchain

### 4. Settle Debts
- Check "Dashboard" tab for balances
- See who owes whom
- Click "Settle All Debts" to pay instantly

## 🛠️ Technology Stack

- **Frontend**: Streamlit (Python)
- **Blockchain**: Ethereum, Polygon L2
- **Smart Contracts**: Solidity (coming soon)
- **Storage**: IPFS for receipts
- **Styling**: Custom CSS with crypto-themed design

## 🎨 Design Philosophy

ChainSplit features a distinctive **cyber-futuristic** aesthetic with:
- **Syne** font for headers (bold, modern)
- **Space Mono** for body text (technical, monospace)
- Dark theme with neon green/cyan accents
- Glassmorphism cards with subtle animations
- Blockchain-inspired visual language

## 📊 Demo Data

The app includes mock data for demonstration:
- Transaction hashes (simulated)
- IPFS receipt hashes (simulated)
- Balance calculations
- Group management

**Note**: This is a prototype. For production use, integrate with actual Web3 libraries (web3.py, ethers.js) and deploy real smart contracts.

## 🔐 Security Considerations

⚠️ **Important**: This is a demonstration prototype.

For production deployment:
- [ ] Audit smart contracts (use CertiK, OpenZeppelin)
- [ ] Implement proper wallet authentication (WalletConnect)
- [ ] Add transaction signing
- [ ] Secure IPFS integration
- [ ] Implement rate limiting
- [ ] Add error handling for network failures

## 🗺️ Roadmap

### Phase 1 (Current - MVP)
- ✅ Group creation
- ✅ Expense tracking
- ✅ Balance calculations
- ✅ Mock blockchain integration

### Phase 2 (Next 3 months)
- [ ] Real Web3 integration (web3.py)
- [ ] Deploy smart contracts to testnet
- [ ] IPFS receipt uploads (Pinata)
- [ ] MetaMask connection

### Phase 3 (6 months)
- [ ] Mainnet deployment
- [ ] Mobile app (React Native)
- [ ] Advanced features (recurring expenses, analytics)
- [ ] Multi-currency support

## 🤝 Contributing

We welcome contributions! Here's how:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👥 Team

- **Smart Contract Developer** - Blockchain logic
- **Frontend Developer** - UI/UX implementation
- **Product Manager** - Vision and roadmap
- **Designer** - Visual identity

## 📧 Contact

- **Website**: [chainsplit.io](https://chainsplit.io)
- **Email**: hello@chainsplit.io
- **Discord**: [Join our community](https://discord.gg/chainsplit)
- **Twitter**: [@chainsplit](https://twitter.com/chainsplit)

## 🙏 Acknowledgments

- Built for NEOMA MSc Fintech & DeFi course
- Inspired by Splitwise, Venmo, and Web3 principles
- Powered by Streamlit and Ethereum ecosystem

---

**Made with ⛓️ and 💚 by the ChainSplit Team**
