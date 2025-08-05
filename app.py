
import streamlit as st
import asyncio
import json
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime
from fast_agent import FastFinancialAgent
from financial_tools import FinancialCalculator, FinancialValidator
import time

# Page configuration
st.set_page_config(
    page_title="Financial Literacy Agent",
    page_icon="💰",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
    .main .block-container {
        max-width: 100% !important;
        padding-left: 1rem !important;
        padding-right: 1rem !important;
        padding-top: 1rem !important;
    }
    .element-container {
        width: 100% !important;
    }
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 1.5rem;
    }
    .sub-header {
        font-size: 1.3rem;
        color: #2c3e50;
        margin-bottom: 1rem;
    }
    .info-box {
        background-color: #f8f9fa;
        padding: 1.5rem;
        border-radius: 12px;
        border-left: 4px solid #1f77b4;
        margin: 1rem 0;
        width: 100%;
        box-sizing: border-box;
    }
    .success-box {
        background-color: #ffebee;
        padding: 1.5rem;
        border-radius: 12px;
        border-left: 4px solid #e53e3e;
        margin: 1rem 0;
        width: 100%;
        box-sizing: border-box;
    }
    .warning-box {
        background-color: #fff3cd;
        padding: 1.5rem;
        border-radius: 12px;
        border-left: 4px solid #ffc107;
        margin: 1rem 0;
        width: 100%;
        box-sizing: border-box;
    }
    .red-response {
        background-color: #ffebee;
        padding: 2rem;
        border-radius: 15px;
        border-left: 6px solid #e53e3e;
        margin: 1rem 0;
        color: #c62828;
        width: 100%;
        box-sizing: border-box;
        font-size: 1.1rem;
        line-height: 1.6;
    }
    .red-response h3 {
        color: #d32f2f;
        margin-bottom: 1rem;
        font-size: 1.4rem;
    }
    .red-response p, .red-response div {
        color: #c62828;
        font-weight: 500;
    }
    .stButton > button {
        background-color: #1f77b4;
        color: white;
        border-radius: 10px;
        padding: 0.75rem 2rem;
        font-weight: bold;
        width: 100%;
        font-size: 1rem;
    }
    .stButton > button:hover {
        background-color: #1565c0;
    }
    .stTextArea > div > div > textarea {
        font-size: 1rem;
        padding: 1rem;
        border-radius: 10px;
    }
    .stTextInput > div > div > input {
        font-size: 1rem;
        padding: 0.75rem;
    }
    .stTabs [data-baseweb="tab-list"] {
        gap: 2rem;
    }
    .stTabs [data-baseweb="tab"] {
        padding: 0.75rem 1.5rem;
        font-size: 1rem;
        font-weight: 600;
    }
    .chat-message {
        background-color: #f8f9fa;
        padding: 1rem;
        border-radius: 10px;
        margin: 0.5rem 0;
        border-left: 3px solid #1f77b4;
        width: 100%;
        box-sizing: border-box;
    }
    .css-1d391kg {
        width: 300px;
    }
    .stMarkdown {
        margin-bottom: 0.5rem;
    }
</style>
""", unsafe_allow_html=True)

if 'agent' not in st.session_state:
    st.session_state.agent = None
if 'chat_history' not in st.session_state:
    st.session_state.chat_history = []
if 'current_topic' not in st.session_state:
    st.session_state.current_topic = None

def initialize_agent():
    try:
        if st.session_state.agent is None:
            with st.spinner("Initializing Financial Literacy Agent..."):
                st.session_state.agent = FastFinancialAgent()
        return True
    except Exception as e:
        st.error(f"Failed to initialize agent: {str(e)}")
        st.info("Please check your API key configuration in the .env file")
        return False

def create_sidebar():
    st.sidebar.markdown("## 🎯 Quick Tools")
    
    # Quick calculators
    st.sidebar.markdown("### 📊 Calculators")
    
    # EMI Calculator
    with st.sidebar.expander("EMI Calculator", expanded=False):
        principal = st.number_input("Loan Amount (₹)", min_value=1000, value=100000, step=1000)
        rate = st.number_input("Interest Rate (%)", min_value=1.0, max_value=30.0, value=10.0, step=0.1)
        tenure = st.number_input("Tenure (months)", min_value=12, value=60, step=12)
        
        if st.button("Calculate EMI"):
            try:
                result = FinancialCalculator.calculate_emi(principal, rate, tenure)
                st.success(f"EMI: ₹{result['emi']:,.2f}")
                st.info(f"Total Interest: ₹{result['total_interest']:,.2f}")
            except Exception as e:
                st.error(f"Calculation error: {str(e)}")
    
    # Compound Interest Calculator
    with st.sidebar.expander("Compound Interest Calculator", expanded=False):
        principal_ci = st.number_input("Principal Amount (₹)", min_value=1000, value=10000, step=1000)
        rate_ci = st.number_input("Interest Rate (%)", min_value=1.0, max_value=30.0, value=8.0, step=0.1)
        time_ci = st.number_input("Time (years)", min_value=1, value=5, step=1)
        
        if st.button("Calculate Interest"):
            try:
                result = FinancialCalculator.calculate_compound_interest(principal_ci, rate_ci, time_ci)
                st.success(f"Total Amount: ₹{result['total_amount']:,.2f}")
                st.info(f"Interest Earned: ₹{result['interest']:,.2f}")
            except Exception as e:
                st.error(f"Calculation error: {str(e)}")
    
    # Budget Calculator
    with st.sidebar.expander("Budget Calculator", expanded=False):
        income = st.number_input("Monthly Income (₹)", min_value=10000, value=50000, step=5000)
        
        if st.button("Calculate Budget"):
            try:
                result = FinancialCalculator.calculate_budget_allocation(income)
                st.success("Budget Allocation (50-30-20 Rule):")
                st.write(f"Needs: ₹{result['needs']:,.2f}")
                st.write(f"Wants: ₹{result['wants']:,.2f}")
                st.write(f"Savings: ₹{result['savings']:,.2f}")
            except Exception as e:
                st.error(f"Calculation error: {str(e)}")
    
    # Validation Tools
    st.sidebar.markdown("### ✅ Validation Tools")
    
    with st.sidebar.expander("Validate UPI ID", expanded=False):
        upi_id = st.text_input("Enter UPI ID")
        if st.button("Validate"):
            if upi_id:
                is_valid = FinancialValidator.validate_upi_id(upi_id)
                if is_valid:
                    st.success("✅ Valid UPI ID")
                else:
                    st.error("❌ Invalid UPI ID")
            else:
                st.warning("Please enter a UPI ID")
    
    with st.sidebar.expander("Validate Mobile Number", expanded=False):
        mobile = st.text_input("Enter Mobile Number")
        if st.button("Validate Mobile"):
            if mobile:
                is_valid = FinancialValidator.validate_mobile_number(mobile)
                if is_valid:
                    st.success("✅ Valid Mobile Number")
                else:
                    st.error("❌ Invalid Mobile Number")
            else:
                st.warning("Please enter a mobile number")

def create_main_content():
    """Create the main content area"""
    
    # Header
    st.markdown('<h1 class="main-header">💰 Financial Literacy Agent</h1>', unsafe_allow_html=True)
    st.markdown('<p style="text-align: center; font-size: 1.2rem; color: #666;">Your AI-powered guide to financial literacy and smart money management</p>', unsafe_allow_html=True)
    
    # Initialize agent
    if not initialize_agent():
        return
    
    # Create tabs for different features
    tab1, tab2, tab3, tab4, tab5 = st.tabs(["💬 Chat Assistant", "📚 Learning Hub", "📊 Financial Tools", "🔍 Scam Alert", "📈 Investment Guide"])
    
    with tab1:
        create_chat_interface()
    
    with tab2:
        create_learning_hub()
    
    with tab3:
        create_financial_tools()
    
    with tab4:
        create_scam_alert()
    
    with tab5:
        create_investment_guide()

def create_chat_interface():
    """Create the chat interface"""
    st.markdown('<h2 class="sub-header">💬 Ask Your Financial Questions</h2>', unsafe_allow_html=True)
    
    # Chat input - full width
    user_input = st.text_area("Ask me anything about UPI, scams, interest rates, budgeting, or personal finance:", 
                             height=120, placeholder="Example: How do I use UPI safely?")
    
    # Full width button
    if st.button("🚀 Ask AI Assistant", use_container_width=True):
        if user_input.strip():
            process_user_query(user_input)
        else:
            st.warning("⚠️ Please enter a question to get started!")
    
    # Display chat history
    if st.session_state.chat_history:
        st.markdown("### 📝 Conversation History")
        for i, (query, response, timestamp) in enumerate(st.session_state.chat_history):
            with st.expander(f"Q: {query[:50]}... ({timestamp})", expanded=False):
                st.markdown(f"**Question:** {query}")
                st.markdown(f"**Answer:** {response}")

def create_learning_hub():
    """Create the learning hub with educational content"""
    st.markdown('<h2 class="sub-header">📚 Financial Education Hub</h2>', unsafe_allow_html=True)
    
    # Topic selection
    topic = st.selectbox("Choose a topic to learn about:", 
                        ["UPI & Digital Payments", "Avoiding Scams", "Interest Rates", 
                         "Budgeting", "Personal Finance", "Investment Basics"])
    
    if topic == "UPI & Digital Payments":
        display_upi_content()
    elif topic == "Avoiding Scams":
        display_scam_content()
    elif topic == "Interest Rates":
        display_interest_content()
    elif topic == "Budgeting":
        display_budgeting_content()
    elif topic == "Personal Finance":
        display_personal_finance_content()
    elif topic == "Investment Basics":
        display_investment_content()
    
    # Add AI Chat section for Learning Hub
    st.markdown("---")
    st.markdown("### 🤖 Ask AI About This Topic")
    
    learning_query = st.text_area(f"Ask a specific question about {topic}:", 
                                  height=100,
                                  placeholder=f"Example: How does {topic.lower()} work in detail?")
    
    # Full width button
    if st.button(f"🎓 Learn About {topic}", key="learning_ai", use_container_width=True):
        if learning_query.strip():
            # Add topic context to the query
            contextual_query = f"Regarding {topic}: {learning_query}"
            process_learning_query(contextual_query, topic)
        else:
            st.warning("⚠️ Please enter a question to learn more!")

def create_financial_tools():
    """Create financial tools and calculators"""
    st.markdown('<h2 class="sub-header">📊 Financial Tools & Calculators</h2>', unsafe_allow_html=True)
    
    tool_type = st.selectbox("Select a tool:", 
                            ["EMI Calculator", "Compound Interest Calculator", 
                             "Budget Planner", "Emergency Fund Calculator"])
    
    if tool_type == "EMI Calculator":
        create_emi_calculator()
    elif tool_type == "Compound Interest Calculator":
        create_compound_interest_calculator()
    elif tool_type == "Budget Planner":
        create_budget_planner()
    elif tool_type == "Emergency Fund Calculator":
        create_emergency_fund_calculator()

def create_scam_alert():
    """Create scam alert and prevention section"""
    st.markdown('<h2 class="sub-header">🔍 Scam Alert & Prevention</h2>', unsafe_allow_html=True)
    
    # Display current alerts
    st.markdown('<div class="warning-box">', unsafe_allow_html=True)
    st.markdown("### 🚨 Current Scam Alerts")
    st.markdown("""
    - **UPI Scams**: Fake payment requests with urgent messages
    - **Investment Scams**: Promises of high returns with low risk
    - **KYC Scams**: Fake calls asking for personal details
    """)
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Red flags
    st.markdown('<div class="info-box">', unsafe_allow_html=True)
    st.markdown("### 🚩 Red Flags to Watch For")
    st.markdown("""
    - Urgent payment requests
    - Promises of unrealistic returns
    - Requests for OTP or PIN
    - Pressure tactics
    - Unverified sources
    """)
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Add AI Chat section for Scam Alert
    st.markdown("---")
    st.markdown("### 🤖 Ask AI About Scam Prevention")
    
    scam_query = st.text_area("Ask about a specific scam or security concern:", 
                              height=100,
                              placeholder="Example: Is this message/call a scam? Paste suspicious content here...")
    
    # Full width button
    if st.button("🛡️ Analyze for Scams", key="scam_ai", use_container_width=True):
        if scam_query.strip():
            # Add scam context to the query
            contextual_query = f"Scam Prevention: {scam_query}"
            process_scam_query(contextual_query)
        else:
            st.warning("⚠️ Please describe the suspicious activity or message!")

def create_investment_guide():
    """Create investment guide"""
    st.markdown('<h2 class="sub-header">📈 Investment Guide</h2>', unsafe_allow_html=True)
    
    # Investment options
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 💰 Low Risk Options")
        st.markdown("""
        - Fixed Deposits
        - Government Bonds
        - Public Provident Fund (PPF)
        - Sukanya Samriddhi Yojana
        """)
    
    with col2:
        st.markdown("### 📈 Medium Risk Options")
        st.markdown("""
        - Mutual Funds
        - Corporate Bonds
        - Real Estate
        - National Pension System (NPS)
        """)
    
    # Investment calculator
    st.markdown("### 🧮 Investment Calculator")
    principal = st.number_input("Initial Investment (₹)", min_value=1000, value=10000)
    monthly_investment = st.number_input("Monthly Investment (₹)", min_value=0, value=5000)
    years = st.number_input("Investment Period (years)", min_value=1, value=10)
    expected_return = st.number_input("Expected Annual Return (%)", min_value=1.0, value=12.0, step=0.5)
    
    if st.button("Calculate Investment Growth"):
        calculate_investment_growth(principal, monthly_investment, years, expected_return)

def process_user_query(query: str):
    """Process user query using the agent"""
    try:
        with st.spinner("🤔 Thinking..."):
            # Run the agent asynchronously
            loop = asyncio.new_event_loop()
            asyncio.set_event_loop(loop)
            response = loop.run_until_complete(st.session_state.agent.process_query(query))
            loop.close()
        
        # Add to chat history
        timestamp = datetime.now().strftime("%H:%M")
        st.session_state.chat_history.append((query, response, timestamp))
        
        # Display response with red styling
        st.markdown('<div class="red-response">', unsafe_allow_html=True)
        st.markdown("### 🔥 AI Response")
        st.markdown(response)
        st.markdown('</div>', unsafe_allow_html=True)
        
    except Exception as e:
        st.error(f"Error processing query: {str(e)}")

def display_upi_content():
    """Display UPI educational content"""
    st.markdown('<div class="info-box">', unsafe_allow_html=True)
    st.markdown("### 💳 What is UPI?")
    st.markdown("UPI (Unified Payments Interface) is India's instant real-time payment system that enables instant money transfer between bank accounts.")
    st.markdown('</div>', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### ✅ How to Use UPI")
        st.markdown("""
        1. Download a UPI-enabled app
        2. Link your bank account
        3. Set up UPI PIN
        4. Add beneficiary
        5. Transfer money
        """)
    
    with col2:
        st.markdown("### 🛡️ Safety Tips")
        st.markdown("""
        - Never share UPI PIN
        - Verify recipient details
        - Use trusted apps only
        - Enable notifications
        - Keep mobile updated
        """)

def display_scam_content():
    """Display scam prevention content"""
    st.markdown('<div class="warning-box">', unsafe_allow_html=True)
    st.markdown("### 🚨 Common Scams")
    st.markdown("""
    - **Fake UPI requests**: Never pay to receive money
    - **Investment scams**: Verify SEBI registration
    - **KYC scams**: Never share OTP over calls
    - **QR code scams**: Verify before scanning
    """)
    st.markdown('</div>', unsafe_allow_html=True)

def display_interest_content():
    """Display interest rate content"""
    st.markdown("### 📊 Understanding Interest Rates")
    
    # Current rates
    st.markdown("#### Current Rates (Approximate)")
    rates_data = {
        "Account Type": ["Savings Account", "Fixed Deposit (1 year)", "Home Loan", "Personal Loan", "Credit Card"],
        "Interest Rate": ["2.5% - 7%", "6.5% - 8.5%", "8.5% - 10.5%", "10.5% - 18%", "36% - 48%"]
    }
    df = pd.DataFrame(rates_data)
    st.table(df)

def display_budgeting_content():
    """Display budgeting content"""
    st.markdown("### 💰 Budgeting Methods")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("#### 50-30-20 Rule")
        st.markdown("""
        - **50%** Needs (rent, food, utilities)
        - **30%** Wants (entertainment, shopping)
        - **20%** Savings & investments
        """)
    
    with col2:
        st.markdown("#### Envelope Method")
        st.markdown("""
        - Allocate cash to categories
        - Physical or digital envelopes
        - Helps control spending
        """)

def display_personal_finance_content():
    """Display personal finance content"""
    st.markdown("### 🎯 Financial Planning Steps")
    st.markdown("""
    1. **Assess** your current financial situation
    2. **Set** clear financial goals
    3. **Create** a budget
    4. **Build** emergency fund
    5. **Start** investing early
    6. **Review** and adjust regularly
    """)

def display_investment_content():
    """Display investment basics"""
    st.markdown("### 📈 Investment Basics")
    
    # Risk levels
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("#### 🟢 Low Risk")
        st.markdown("- Fixed Deposits")
        st.markdown("- Government Bonds")
        st.markdown("- PPF")
    
    with col2:
        st.markdown("#### 🟡 Medium Risk")
        st.markdown("- Mutual Funds")
        st.markdown("- Corporate Bonds")
        st.markdown("- Real Estate")
    
    with col3:
        st.markdown("#### 🔴 High Risk")
        st.markdown("- Stocks")
        st.markdown("- Cryptocurrency")
        st.markdown("- Commodities")

def create_emi_calculator():
    """Create EMI calculator with visualization"""
    st.markdown("### 🏦 EMI Calculator")
    
    col1, col2 = st.columns(2)
    
    with col1:
        principal = st.number_input("Loan Amount (₹)", min_value=10000, value=500000, step=10000)
        rate = st.number_input("Interest Rate (% p.a.)", min_value=1.0, max_value=30.0, value=10.5, step=0.1)
        tenure_years = st.number_input("Loan Tenure (years)", min_value=1, value=20, step=1)
        tenure_months = tenure_years * 12
    
    if st.button("Calculate EMI"):
        try:
            result = FinancialCalculator.calculate_emi(principal, rate, tenure_months)
            
            with col2:
                st.metric("Monthly EMI", f"₹{result['emi']:,.2f}")
                st.metric("Total Interest", f"₹{result['total_interest']:,.2f}")
                st.metric("Total Payment", f"₹{result['total_payment']:,.2f}")
            
            # Create visualization
            create_emi_chart(principal, rate, tenure_months, result)
            
        except Exception as e:
            st.error(f"Calculation error: {str(e)}")

def create_emi_chart(principal, rate, tenure, result):
    """Create EMI breakdown chart"""
    # Create pie chart for payment breakdown
    labels = ['Principal', 'Interest']
    values = [principal, result['total_interest']]
    
    fig = go.Figure(data=[go.Pie(labels=labels, values=values, hole=0.3)])
    fig.update_layout(title="Payment Breakdown", showlegend=True)
    st.plotly_chart(fig, use_container_width=True)

def create_compound_interest_calculator():
    """Create compound interest calculator"""
    st.markdown("### 📈 Compound Interest Calculator")
    
    col1, col2 = st.columns(2)
    
    with col1:
        principal = st.number_input("Principal Amount (₹)", min_value=1000, value=10000, step=1000)
        rate = st.number_input("Interest Rate (% p.a.)", min_value=1.0, max_value=30.0, value=8.0, step=0.1)
        time = st.number_input("Time Period (years)", min_value=1, value=10, step=1)
    
    if st.button("Calculate Compound Interest"):
        try:
            result = FinancialCalculator.calculate_compound_interest(principal, rate, time)
            
            with col2:
                st.metric("Principal", f"₹{result['principal']:,.2f}")
                st.metric("Interest Earned", f"₹{result['interest']:,.2f}")
                st.metric("Total Amount", f"₹{result['total_amount']:,.2f}")
            
            # Create growth chart
            create_growth_chart(principal, rate, time)
            
        except Exception as e:
            st.error(f"Calculation error: {str(e)}")

def create_growth_chart(principal, rate, time):
    """Create compound interest growth chart"""
    years = list(range(int(time) + 1))
    amounts = [principal * (1 + rate/100) ** year for year in years]
    
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=years, y=amounts, mode='lines+markers', name='Amount'))
    fig.update_layout(title="Compound Interest Growth", xaxis_title="Years", yaxis_title="Amount (₹)")
    st.plotly_chart(fig, use_container_width=True)

def create_budget_planner():
    """Create budget planner"""
    st.markdown("### 💰 Budget Planner")
    
    income = st.number_input("Monthly Income (₹)", min_value=10000, value=50000, step=5000)
    
    if st.button("Generate Budget Plan"):
        try:
            result = FinancialCalculator.calculate_budget_allocation(income)
            
            # Create budget visualization
            categories = ['Needs (50%)', 'Wants (30%)', 'Savings (20%)']
            amounts = [result['needs'], result['wants'], result['savings']]
            
            fig = go.Figure(data=[go.Bar(x=categories, y=amounts, text=[f'₹{amt:,.0f}' for amt in amounts], textposition='auto')])
            fig.update_layout(title="Budget Allocation (50-30-20 Rule)", yaxis_title="Amount (₹)")
            st.plotly_chart(fig, use_container_width=True)
            
            # Display breakdown
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Needs", f"₹{result['needs']:,.2f}")
            with col2:
                st.metric("Wants", f"₹{result['wants']:,.2f}")
            with col3:
                st.metric("Savings", f"₹{result['savings']:,.2f}")
                
        except Exception as e:
            st.error(f"Calculation error: {str(e)}")

def create_emergency_fund_calculator():
    """Create emergency fund calculator"""
    st.markdown("### 🆘 Emergency Fund Calculator")
    
    monthly_expenses = st.number_input("Monthly Expenses (₹)", min_value=5000, value=25000, step=1000)
    months = st.slider("Months of expenses to save", min_value=3, max_value=12, value=6)
    
    if st.button("Calculate Emergency Fund"):
        try:
            result = FinancialCalculator.calculate_emergency_fund(monthly_expenses, months)
            
            col1, col2 = st.columns(2)
            with col1:
                st.metric("Emergency Fund Needed", f"₹{result['emergency_fund']:,.2f}")
                st.metric("Monthly Savings Needed", f"₹{result['monthly_savings_needed']:,.2f}")
            
            with col2:
                st.info(f"Recommended: {result['recommended_months']} months of expenses")
                
        except Exception as e:
            st.error(f"Calculation error: {str(e)}")

def calculate_investment_growth(principal, monthly_investment, years, expected_return):
    """Calculate and display investment growth"""
    try:
        # Calculate growth
        total_investment = principal
        final_amount = principal
        
        for year in range(1, years + 1):
            total_investment += monthly_investment * 12
            final_amount = final_amount * (1 + expected_return/100) + monthly_investment * 12 * (1 + expected_return/100) ** 0.5
        
        # Display results
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Total Investment", f"₹{total_investment:,.2f}")
        with col2:
            st.metric("Final Amount", f"₹{final_amount:,.2f}")
        with col3:
            st.metric("Returns", f"₹{final_amount - total_investment:,.2f}")
        
        # Create growth chart
        years_list = list(range(years + 1))
        investment_values = [principal + monthly_investment * 12 * year for year in years_list]
        final_values = [principal * (1 + expected_return/100) ** year + 
                       sum(monthly_investment * 12 * (1 + expected_return/100) ** (year - i) for i in range(year)) 
                       for year in years_list]
        
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=years_list, y=investment_values, mode='lines+markers', name='Total Investment'))
        fig.add_trace(go.Scatter(x=years_list, y=final_values, mode='lines+markers', name='Portfolio Value'))
        fig.update_layout(title="Investment Growth Projection", xaxis_title="Years", yaxis_title="Amount (₹)")
        st.plotly_chart(fig, use_container_width=True)
        
    except Exception as e:
        st.error(f"Calculation error: {str(e)}")


def process_learning_query(query: str, topic: str):
    """Process learning-specific query using the agent"""
    try:
        with st.spinner(f"🎓 Learning about {topic}..."):
            # Run the agent asynchronously
            loop = asyncio.new_event_loop()
            asyncio.set_event_loop(loop)
            response = loop.run_until_complete(st.session_state.agent.process_query(query))
            loop.close()

        # Display response with learning context - red styling
        st.markdown('<div class="red-response">', unsafe_allow_html=True)
        st.markdown(f"### 🎓 Learning: {topic}")
        st.markdown(response)
        st.markdown('</div>', unsafe_allow_html=True)

    except Exception as e:
        st.error(f"Error processing learning query: {str(e)}")


def process_scam_query(query: str):
    """Process scam-related query using the agent"""
    try:
        with st.spinner("🛡️ Analyzing for scam indicators..."):
            # Run the agent asynchronously
            loop = asyncio.new_event_loop()
            asyncio.set_event_loop(loop)
            response = loop.run_until_complete(st.session_state.agent.process_query(query))
            loop.close()

        # Display response with security context - red styling
        st.markdown('<div class="red-response">', unsafe_allow_html=True)
        st.markdown("### 🛡️ Security Analysis")
        st.markdown(response)
        st.markdown('</div>', unsafe_allow_html=True)

    except Exception as e:
        st.error(f"Error processing scam query: {str(e)}")

def main():
    """Main function to run the Streamlit app"""
    try:
        # Create sidebar
        create_sidebar()
        
        # Create main content
        create_main_content()
        
    except Exception as e:
        st.error(f"Application error: {str(e)}")
        st.info("Please check your configuration and try again.")

if __name__ == "__main__":
    main() 