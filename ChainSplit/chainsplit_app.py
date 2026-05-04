import streamlit as st
import pandas as pd
from datetime import datetime
import json
import hashlib

# Page configuration
st.set_page_config(
    page_title="ChainSplit - Decentralized Expense Sharing",
    page_icon="⛓️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for styling
st.markdown("""
<style>
    /* Import Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Space+Mono:wght@400;700&family=Syne:wght@400;600;700;800&display=swap');
    
    /* Global Styling */
    .main {
        background: linear-gradient(135deg, #0a0e27 0%, #1a1f3a 100%);
    }
    
    /* Headers */
    h1, h2, h3 {
        font-family: 'Syne', sans-serif;
        color: #00ff88;
        font-weight: 700;
        letter-spacing: -0.02em;
    }
    
    /* Main Title */
    .main-title {
        font-family: 'Syne', sans-serif;
        font-size: 3.5rem;
        font-weight: 800;
        background: linear-gradient(135deg, #00ff88 0%, #00ccff 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        margin-bottom: 0.5rem;
        text-align: center;
    }
    
    .subtitle {
        font-family: 'Space Mono', monospace;
        color: #8892b0;
        text-align: center;
        font-size: 1.1rem;
        margin-bottom: 2rem;
    }
    
    /* Card Styling */
    .metric-card {
        background: rgba(255, 255, 255, 0.03);
        border: 1px solid rgba(0, 255, 136, 0.2);
        border-radius: 16px;
        padding: 24px;
        backdrop-filter: blur(10px);
        transition: all 0.3s ease;
    }
    
    .metric-card:hover {
        border-color: rgba(0, 255, 136, 0.5);
        transform: translateY(-2px);
        box-shadow: 0 8px 32px rgba(0, 255, 136, 0.1);
    }
    
    /* Buttons */
    .stButton>button {
        background: linear-gradient(135deg, #00ff88 0%, #00ccff 100%);
        color: #0a0e27;
        font-family: 'Syne', sans-serif;
        font-weight: 700;
        border: none;
        border-radius: 12px;
        padding: 12px 32px;
        font-size: 1rem;
        transition: all 0.3s ease;
        text-transform: uppercase;
        letter-spacing: 0.05em;
    }
    
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 24px rgba(0, 255, 136, 0.3);
    }
    
    /* Sidebar */
    .css-1d391kg {
        background: rgba(10, 14, 39, 0.95);
        border-right: 1px solid rgba(0, 255, 136, 0.1);
    }
    
    /* Text Input */
    .stTextInput>div>div>input {
        background: rgba(255, 255, 255, 0.05);
        border: 1px solid rgba(0, 255, 136, 0.2);
        border-radius: 8px;
        color: #fff;
        font-family: 'Space Mono', monospace;
    }
    
    /* Success/Info/Warning boxes */
    .stAlert {
        border-radius: 12px;
        border-left: 4px solid #00ff88;
        font-family: 'Space Mono', monospace;
    }
    
    /* Tabs */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
    }
    
    .stTabs [data-baseweb="tab"] {
        background: rgba(255, 255, 255, 0.03);
        border-radius: 8px;
        color: #8892b0;
        font-family: 'Syne', sans-serif;
        font-weight: 600;
    }
    
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, #00ff88 0%, #00ccff 100%);
        color: #0a0e27;
    }
    
    /* Blockchain Hash Display */
    .hash-display {
        font-family: 'Space Mono', monospace;
        background: rgba(0, 255, 136, 0.1);
        border: 1px solid rgba(0, 255, 136, 0.3);
        border-radius: 8px;
        padding: 12px;
        color: #00ff88;
        font-size: 0.85rem;
        overflow-x: auto;
    }
    
    /* Status Badge */
    .status-badge {
        display: inline-block;
        padding: 4px 12px;
        border-radius: 16px;
        font-family: 'Space Mono', monospace;
        font-size: 0.75rem;
        font-weight: 700;
        text-transform: uppercase;
    }
    
    .status-pending {
        background: rgba(255, 193, 7, 0.2);
        color: #ffc107;
        border: 1px solid #ffc107;
    }
    
    .status-settled {
        background: rgba(0, 255, 136, 0.2);
        color: #00ff88;
        border: 1px solid #00ff88;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'wallet_connected' not in st.session_state:
    st.session_state.wallet_connected = False
    st.session_state.wallet_address = ""
    st.session_state.groups = []
    st.session_state.expenses = []
    st.session_state.selected_group = None

# Helper functions
def generate_tx_hash():
    """Generate a mock transaction hash"""
    random_data = f"{datetime.now()}{st.session_state.wallet_address}"
    return "0x" + hashlib.sha256(random_data.encode()).hexdigest()[:40]

def calculate_balances(expenses, user_address):
    """Calculate who owes whom"""
    balances = {}
    
    for expense in expenses:
        payer = expense['payer']
        amount_per_person = expense['amount'] / len(expense['participants'])
        
        for participant in expense['participants']:
            if participant != payer:
                if participant not in balances:
                    balances[participant] = 0
                balances[participant] += amount_per_person
    
    user_owes = balances.get(user_address, 0)
    user_owed = sum([amt for addr, amt in balances.items() if addr != user_address])
    
    return user_owes, user_owed, balances

# Sidebar - Wallet Connection
with st.sidebar:
    st.markdown("### ⛓️ ChainSplit")
    st.markdown("---")
    
    if not st.session_state.wallet_connected:
        st.markdown("#### Connect Your Wallet")
        wallet_address = st.text_input(
            "Wallet Address or ENS",
            placeholder="0x... or vitalik.eth",
            help="Enter your Ethereum wallet address"
        )
        
        network = st.selectbox(
            "Network",
            ["Polygon Mumbai (Testnet)", "Ethereum Mainnet", "Polygon Mainnet", "Arbitrum One"],
            help="Select blockchain network"
        )
        
        if st.button("🔗 Connect Wallet", use_container_width=True):
            if wallet_address:
                st.session_state.wallet_connected = True
                st.session_state.wallet_address = wallet_address
                st.rerun()
            else:
                st.error("Please enter a valid wallet address")
    else:
        st.success("✅ Wallet Connected")
        st.markdown(f"**Address:** `{st.session_state.wallet_address[:6]}...{st.session_state.wallet_address[-4:]}`")
        st.markdown(f"**Network:** Polygon Mumbai")
        st.markdown(f"**Balance:** 2.45 MATIC")
        
        if st.button("🔌 Disconnect", use_container_width=True):
            st.session_state.wallet_connected = False
            st.session_state.wallet_address = ""
            st.rerun()
        
        st.markdown("---")
        st.markdown("#### 📊 Quick Stats")
        st.metric("Active Groups", len(st.session_state.groups))
        st.metric("Total Expenses", len(st.session_state.expenses))
        
        st.markdown("---")
        st.markdown("#### 🔗 Resources")
        st.markdown("[📖 Documentation](https://docs.chainsplit.io)")
        st.markdown("[💬 Discord Community](https://discord.gg/chainsplit)")
        st.markdown("[🐦 Twitter](https://twitter.com/chainsplit)")
        st.markdown("[📝 GitHub](https://github.com/chainsplit)")

# Main Content
if not st.session_state.wallet_connected:
    # Landing Page
    st.markdown('<h1 class="main-title">ChainSplit</h1>', unsafe_allow_html=True)
    st.markdown('<p class="subtitle">Split Expenses. Keep Trust Decentralized.</p>', unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div class="metric-card">
            <h3 style="color: #00ff88; margin-top: 0;">🔒 Trustless</h3>
            <p style="color: #8892b0; font-family: 'Space Mono', monospace;">
                Smart contracts enforce fairness. No intermediaries, no disputes.
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="metric-card">
            <h3 style="color: #00ccff; margin-top: 0;">⚡ Instant</h3>
            <p style="color: #8892b0; font-family: 'Space Mono', monospace;">
                Settle debts in seconds. No bank delays, no waiting.
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="metric-card">
            <h3 style="color: #00ff88; margin-top: 0;">🌍 Global</h3>
            <p style="color: #8892b0; font-family: 'Space Mono', monospace;">
                Works anywhere. No borders, no currency conversion fees.
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    st.info("👈 **Connect your wallet** in the sidebar to get started!")
    
    st.markdown("---")
    
    st.markdown("### 🎯 How It Works")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown("#### 1️⃣ Connect")
        st.write("Link your crypto wallet (MetaMask, WalletConnect)")
    
    with col2:
        st.markdown("#### 2️⃣ Create Group")
        st.write("Add friends via wallet addresses or ENS names")
    
    with col3:
        st.markdown("#### 3️⃣ Track Expenses")
        st.write("Log expenses with blockchain-verified receipts")
    
    with col4:
        st.markdown("#### 4️⃣ Settle Up")
        st.write("Pay debts instantly with crypto")

else:
    # Main App Interface
    st.markdown('<h1 class="main-title">ChainSplit Dashboard</h1>', unsafe_allow_html=True)
    
    # Tabs
    tab1, tab2, tab3, tab4 = st.tabs(["📝 My Groups", "💰 Add Expense", "📊 Dashboard", "📜 History"])
    
    # TAB 1: My Groups
    with tab1:
        st.markdown("## My Expense Groups")
        
        col1, col2 = st.columns([2, 1])
        
        with col1:
            if len(st.session_state.groups) == 0:
                st.info("You haven't created any groups yet. Create your first group below!")
            else:
                for idx, group in enumerate(st.session_state.groups):
                    with st.expander(f"🏠 {group['name']} ({len(group['members'])} members)", expanded=True):
                        st.markdown(f"**Created:** {group['created']}")
                        st.markdown(f"**Members:** {', '.join([f'`{m[:6]}...{m[-4:]}`' for m in group['members']])}")
                        st.markdown(f"**Smart Contract:** `{group['contract_address']}`")
                        
                        col_a, col_b = st.columns(2)
                        with col_a:
                            if st.button(f"Select Group", key=f"select_{idx}"):
                                st.session_state.selected_group = idx
                                st.success(f"Selected: {group['name']}")
                        with col_b:
                            st.markdown(f"[View on Polygonscan →](https://mumbai.polygonscan.com/address/{group['contract_address']})")
        
        with col2:
            st.markdown("### ➕ Create New Group")
            
            with st.form("create_group_form"):
                group_name = st.text_input("Group Name", placeholder="Tokyo Trip 2024")
                group_description = st.text_area("Description (optional)", placeholder="Friends trip to Japan")
                
                members_input = st.text_area(
                    "Member Addresses (one per line)",
                    placeholder="0x742d35Cc6634C0532925a3b844Bc9e7595f0bEb\nvitalik.eth",
                    help="Enter wallet addresses or ENS names"
                )
                
                submitted = st.form_submit_button("🚀 Create Group on Blockchain")
                
                if submitted and group_name:
                    members = [m.strip() for m in members_input.split('\n') if m.strip()]
                    members.append(st.session_state.wallet_address)
                    
                    new_group = {
                        'name': group_name,
                        'description': group_description,
                        'members': list(set(members)),
                        'created': datetime.now().strftime("%Y-%m-%d %H:%M"),
                        'contract_address': generate_tx_hash()
                    }
                    
                    st.session_state.groups.append(new_group)
                    st.success(f"✅ Group '{group_name}' created on blockchain!")
                    st.balloons()
                    st.rerun()
    
    # TAB 2: Add Expense
    with tab2:
        st.markdown("## Add New Expense")
        
        if len(st.session_state.groups) == 0:
            st.warning("⚠️ Please create a group first before adding expenses.")
        else:
            col1, col2 = st.columns([2, 1])
            
            with col1:
                with st.form("add_expense_form"):
                    selected_group_idx = st.selectbox(
                        "Select Group",
                        range(len(st.session_state.groups)),
                        format_func=lambda x: st.session_state.groups[x]['name']
                    )
                    
                    expense_description = st.text_input(
                        "Description",
                        placeholder="Dinner at Sushi Restaurant"
                    )
                    
                    expense_amount = st.number_input(
                        "Amount (USD)",
                        min_value=0.01,
                        step=0.01,
                        format="%.2f"
                    )
                    
                    expense_category = st.selectbox(
                        "Category",
                        ["🍔 Food & Dining", "🚗 Transportation", "🏠 Accommodation", 
                         "🎉 Entertainment", "🛒 Shopping", "💡 Utilities", "📱 Other"]
                    )
                    
                    payer = st.selectbox(
                        "Who Paid?",
                        st.session_state.groups[selected_group_idx]['members'],
                        format_func=lambda x: f"{x[:6]}...{x[-4:]}"
                    )
                    
                    participants = st.multiselect(
                        "Split Between",
                        st.session_state.groups[selected_group_idx]['members'],
                        default=st.session_state.groups[selected_group_idx]['members'],
                        format_func=lambda x: f"{x[:6]}...{x[-4:]}"
                    )
                    
                    split_type = st.radio(
                        "Split Type",
                        ["Equal Split", "Custom Split"],
                        horizontal=True
                    )
                    
                    receipt_upload = st.file_uploader(
                        "Upload Receipt (optional)",
                        type=['png', 'jpg', 'jpeg', 'pdf'],
                        help="Receipt will be stored on IPFS"
                    )
                    
                    submitted = st.form_submit_button("💎 Add to Blockchain")
                    
                    if submitted and expense_description and expense_amount > 0 and participants:
                        tx_hash = generate_tx_hash()
                        ipfs_hash = "Qm" + hashlib.sha256(f"{expense_description}{datetime.now()}".encode()).hexdigest()[:44]
                        
                        new_expense = {
                            'group': st.session_state.groups[selected_group_idx]['name'],
                            'description': expense_description,
                            'amount': expense_amount,
                            'category': expense_category,
                            'payer': payer,
                            'participants': participants,
                            'split_type': split_type,
                            'date': datetime.now().strftime("%Y-%m-%d %H:%M"),
                            'tx_hash': tx_hash,
                            'ipfs_hash': ipfs_hash if receipt_upload else None,
                            'status': 'pending'
                        }
                        
                        st.session_state.expenses.append(new_expense)
                        st.success(f"✅ Expense added to blockchain!")
                        st.markdown(f"**Transaction Hash:** `{tx_hash}`")
                        if receipt_upload:
                            st.markdown(f"**IPFS Hash:** `{ipfs_hash}`")
                        st.balloons()
            
            with col2:
                st.markdown("### 💡 Quick Tips")
                st.info("**Gas Fees:** ~$0.02 on Polygon")
                st.info("**Receipt Storage:** Free on IPFS via Pinata")
                st.info("**Settlement:** Instant crypto payments")
    
    # TAB 3: Dashboard
    with tab3:
        st.markdown("## Settlement Dashboard")
        
        if len(st.session_state.expenses) == 0:
            st.info("No expenses yet. Add your first expense to see your balances!")
        else:
            user_owes, user_owed, balances = calculate_balances(
                st.session_state.expenses,
                st.session_state.wallet_address
            )
            
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.metric("💸 You Owe", f"${user_owes:.2f}", delta=None)
            
            with col2:
                st.metric("💰 You Are Owed", f"${user_owed:.2f}", delta=None)
            
            with col3:
                net_balance = user_owed - user_owes
                st.metric(
                    "📊 Net Balance",
                    f"${abs(net_balance):.2f}",
                    delta=f"{'Positive' if net_balance >= 0 else 'Negative'}",
                    delta_color="normal" if net_balance >= 0 else "inverse"
                )
            
            st.markdown("---")
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("### 💳 Settlement Actions")
                
                if user_owes > 0:
                    st.warning(f"You owe **${user_owes:.2f}** total")
                    
                    if st.button("💎 Settle All Debts", use_container_width=True):
                        tx_hash = generate_tx_hash()
                        st.success(f"✅ Payment sent!")
                        st.markdown(f"**Transaction:** `{tx_hash}`")
                        st.markdown(f"[View on Polygonscan →](https://mumbai.polygonscan.com/tx/{tx_hash})")
                        st.balloons()
                else:
                    st.success("✅ You're all settled up!")
            
            with col2:
                st.markdown("### 📈 Expense Breakdown")
                
                categories = {}
                for expense in st.session_state.expenses:
                    cat = expense['category']
                    categories[cat] = categories.get(cat, 0) + expense['amount']
                
                df_categories = pd.DataFrame(
                    list(categories.items()),
                    columns=['Category', 'Amount']
                )
                st.bar_chart(df_categories.set_index('Category'))
    
    # TAB 4: History
    with tab4:
        st.markdown("## Transaction History")
        
        if len(st.session_state.expenses) == 0:
            st.info("No transaction history yet.")
        else:
            for expense in reversed(st.session_state.expenses):
                with st.expander(
                    f"{expense['category']} - {expense['description']} (${expense['amount']:.2f})",
                    expanded=False
                ):
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        st.markdown(f"**Group:** {expense['group']}")
                        st.markdown(f"**Date:** {expense['date']}")
                        st.markdown(f"**Payer:** `{expense['payer'][:6]}...{expense['payer'][-4:]}`")
                        st.markdown(f"**Split:** {len(expense['participants'])} people")
                    
                    with col2:
                        st.markdown(f"**Amount per person:** ${expense['amount'] / len(expense['participants']):.2f}")
                        status_class = "status-settled" if expense['status'] == 'settled' else "status-pending"
                        st.markdown(
                            f'<span class="status-badge {status_class}">{expense["status"]}</span>',
                            unsafe_allow_html=True
                        )
                    
                    st.markdown(f"**Transaction Hash:**")
                    st.markdown(
                        f'<div class="hash-display">{expense["tx_hash"]}</div>',
                        unsafe_allow_html=True
                    )
                    
                    if expense.get('ipfs_hash'):
                        st.markdown(f"**IPFS Receipt:**")
                        st.markdown(
                            f'<div class="hash-display">{expense["ipfs_hash"]}</div>',
                            unsafe_allow_html=True
                        )
                    
                    st.markdown(f"[View on Polygonscan →](https://mumbai.polygonscan.com/tx/{expense['tx_hash']})")

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #8892b0; font-family: 'Space Mono', monospace; padding: 20px;">
    <p>Built with ⛓️ on Polygon • Secured by Ethereum • Powered by IPFS</p>
    <p style="font-size: 0.85rem;">ChainSplit v1.0.0 • <a href="#" style="color: #00ff88;">Terms</a> • <a href="#" style="color: #00ff88;">Privacy</a> • <a href="#" style="color: #00ff88;">Docs</a></p>
</div>
""", unsafe_allow_html=True)
