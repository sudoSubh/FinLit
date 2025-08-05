# 💰 Financial Literacy Agent

An AI-powered financial literacy assistant built with Python, LangGraph, and Gemini API that helps users understand and navigate essential financial tools and practices. The agent provides reliable content on UPI usage, scam prevention, interest rates, budgeting, and personal finance management.

## 🚀 Features

### 🤖 AI-Powered Assistant
- **Intelligent Query Processing**: Uses LangGraph workflow to analyze and respond to financial questions
- **Gemini AI Integration**: Powered by Google's Gemini Pro model for accurate responses
- **Context-Aware Responses**: Understands user intent and provides relevant information

### 📚 Educational Content
- **UPI & Digital Payments**: Complete guide to using UPI safely
- **Scam Prevention**: Latest alerts and prevention tips
- **Interest Rates**: Understanding different types of interest rates
- **Budgeting Tools**: Multiple budgeting methods and templates
- **Personal Finance**: Comprehensive financial planning guide
- **Investment Basics**: Risk-based investment options

### 🧮 Financial Calculators
- **EMI Calculator**: Calculate loan EMIs with breakdown
- **Compound Interest Calculator**: Investment growth projections
- **Budget Planner**: 50-30-20 rule implementation
- **Emergency Fund Calculator**: Determine required emergency savings
- **Investment Growth Calculator**: Long-term investment projections

### ✅ Validation Tools
- **UPI ID Validator**: Verify UPI ID format
- **Mobile Number Validator**: Validate Indian mobile numbers
- **PAN Card Validator**: Check PAN card format
- **Aadhaar Validator**: Validate Aadhaar number format

### 🎨 Modern UI
- **Streamlit Interface**: Beautiful, responsive web application
- **Interactive Charts**: Plotly visualizations for financial data
- **Real-time Updates**: Live calculations and responses
- **Mobile-Friendly**: Responsive design for all devices

## 🛠️ Installation

### Prerequisites
- Python 3.8 or higher
- Google Gemini API key

### Setup Instructions

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd FinLit
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables**
   Create a `.env` file in the root directory:
   ```env
   GOOGLE_API_KEY=your_gemini_api_key_here
   MODEL_NAME=gemini-pro
   MAX_TOKENS=2048
   TEMPERATURE=0.7
   ```

4. **Get Gemini API Key**
   - Visit [Google AI Studio](https://makersuite.google.com/app/apikey)
   - Create a new API key
   - Add it to your `.env` file

## 🚀 Usage

### Running the Application

1. **Start the Streamlit app**
   ```bash
   streamlit run app.py
   ```

2. **Open your browser**
   Navigate to `http://localhost:8501`

### Using the Agent

#### 💬 Chat Assistant
- Ask questions about any financial topic
- Get instant, AI-powered responses
- View conversation history

#### 📚 Learning Hub
- Explore educational content by topic
- Learn about UPI, scams, interest rates, etc.
- Access step-by-step guides

#### 📊 Financial Tools
- Use interactive calculators
- Generate budget plans
- Calculate EMIs and interest
- Plan emergency funds

#### 🔍 Scam Alert
- View current scam alerts
- Learn red flags to watch for
- Get prevention tips

#### 📈 Investment Guide
- Explore investment options by risk level
- Use investment growth calculator
- Plan long-term investments

## 🏗️ Architecture

### Core Components

1. **Financial Agent** (`financial_agent.py`)
   - LangGraph workflow management
   - Gemini AI integration
   - Query analysis and response generation

2. **Financial Tools** (`financial_tools.py`)
   - Data retrieval from government sources
   - Financial calculations
   - Input validation

3. **Configuration** (`config.py`)
   - Environment variable management
   - API configuration
   - Data source URLs

4. **Web Interface** (`app.py`)
   - Streamlit application
   - Interactive UI components
   - Real-time calculations

### Workflow

```
User Query → Query Analysis → Data Retrieval → Calculations → Response Generation
```

1. **Query Analysis**: Determines topic and required actions
2. **Data Retrieval**: Fetches relevant financial information
3. **Calculations**: Performs financial calculations if needed
4. **Response Generation**: Creates comprehensive response using Gemini

## 📊 Features in Detail

### UPI & Digital Payments
- Complete UPI usage guide
- Safety tips and best practices
- Common scam prevention
- Step-by-step setup instructions

### Scam Prevention
- Current scam alerts
- Red flags identification
- Prevention strategies
- Government resources

### Interest Rates
- Current market rates
- Understanding different types
- Calculation examples
- Factors affecting rates

### Budgeting
- 50-30-20 rule implementation
- Envelope method
- Expense tracking tools
- Savings goal planning

### Personal Finance
- Financial planning steps
- Investment options by risk
- Insurance types
- Tax planning basics
- Debt management strategies

## 🔧 Configuration

### Environment Variables
```env
# Required
GOOGLE_API_KEY=your_gemini_api_key_here

# Optional
MODEL_NAME=gemini-pro
MAX_TOKENS=2048
TEMPERATURE=0.7
RBI_API_URL=https://www.rbi.org.in/
UPI_GOV_URL=https://www.npci.org.in/
SCAM_ALERT_URL=https://www.cybercrime.gov.in/
```

### Customization
- Modify `financial_tools.py` to add new data sources
- Update `config.py` for different API endpoints
- Customize UI in `app.py` for different themes

## 🧪 Testing

### Manual Testing
1. Start the application
2. Test each calculator with different inputs
3. Verify validation tools with various formats
4. Test chat functionality with different queries

### Example Queries
- "How do I use UPI safely?"
- "Calculate EMI for 500000 loan at 10.5% for 20 years"
- "What are the current scam alerts?"
- "Help me create a budget for 50000 monthly income"
- "Explain compound interest with examples"

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- Google Gemini API for AI capabilities
- LangGraph for workflow management
- Streamlit for the web interface
- Government financial portals for reliable data
- RBI, SEBI, and other regulatory bodies for financial information

## 📞 Support

For support or questions:
- Create an issue in the repository
- Check the documentation
- Review the configuration guide

## 🔄 Updates

### Version 1.0.0
- Initial release with core features
- LangGraph workflow implementation
- Gemini AI integration
- Streamlit web interface
- Financial calculators and tools

--- 