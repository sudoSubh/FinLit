import asyncio
import time
import json
from typing import Dict, List, Any, Optional
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from config import Config
from financial_tools import FinancialCalculator, FinancialValidator

class QuotaSafeAgent:
    """Quota-safe financial agent with local fallbacks and rate limiting"""
    
    def __init__(self):
        Config.validate_config()
        
        self.llm = ChatGoogleGenerativeAI(
            model=Config.MODEL_NAME,
            google_api_key=Config.GOOGLE_API_KEY,
            temperature=0.2,  # Even lower for efficiency
            max_tokens=512    # Very conservative token usage
        )
        
        self.calculator = FinancialCalculator()
        self.validator = FinancialValidator()
        self.chat_history = []
        self.last_api_call = 0
        self.min_interval = 2  # Minimum 2 seconds between API calls
        
        # Local knowledge base for common queries
        self.local_responses = {
            "upi_safety": """
🔒 **UPI Safety Tips:**
• Never share UPI PIN with anyone
• Verify recipient details before sending money
• Use only official banking apps
• Don't click suspicious payment links
• Report fraud immediately to your bank
• Check transaction history regularly
            """,
            "scam_prevention": """
🚨 **Common Scam Prevention:**
• Banks never ask for PIN/OTP over phone
• Don't share personal details on unknown calls
• Verify caller identity independently
• Never download apps from unknown sources
• Be cautious of "urgent" money requests
• Use official customer care numbers only
            """,
            "compound_interest": """
📈 **Compound Interest Basics:**
• Interest earned on both principal and previous interest
• Formula: A = P(1 + r/n)^(nt)
• More frequent compounding = higher returns
• Time is your biggest advantage
• Start investing early for maximum benefit
            """,
            "budgeting_basics": """
💰 **Budgeting Fundamentals:**
• 50-30-20 Rule: 50% needs, 30% wants, 20% savings
• Track all expenses for one month
• Categorize spending (fixed vs variable)
• Set realistic financial goals
• Review and adjust monthly
• Build emergency fund first
            """,
            "investment_basics": """
📊 **Investment Principles:**
• Diversify your portfolio
• Understand risk vs return
• Start with SIP in mutual funds
• Don't put all money in one investment
• Review portfolio annually
• Stay invested for long term
            """
        }
    
    def _get_local_response(self, query: str) -> Optional[str]:
        """Get local response for common queries to avoid API calls"""
        query_lower = query.lower()
        
        if any(word in query_lower for word in ["upi", "payment", "transfer", "safe"]):
            return self.local_responses["upi_safety"]
        elif any(word in query_lower for word in ["scam", "fraud", "cheat", "fake"]):
            return self.local_responses["scam_prevention"]
        elif any(word in query_lower for word in ["compound", "interest", "growth"]):
            return self.local_responses["compound_interest"]
        elif any(word in query_lower for word in ["budget", "expense", "spend", "save"]):
            return self.local_responses["budgeting_basics"]
        elif any(word in query_lower for word in ["invest", "mutual fund", "sip", "portfolio"]):
            return self.local_responses["investment_basics"]
        
        return None
    
    def _extract_calculation_request(self, query: str) -> Optional[str]:
        """Extract and perform calculations locally"""
        import re
        numbers = re.findall(r'\d+(?:\.\d+)?', query)
        query_lower = query.lower()
        
        try:
            if "emi" in query_lower and len(numbers) >= 3:
                principal = float(numbers[0])
                rate = float(numbers[1])
                tenure = int(float(numbers[2]))
                
                result = self.calculator.calculate_emi(principal, rate, tenure)
                
                return f"""
💳 **EMI Calculation Result:**
• Loan Amount: ₹{principal:,.0f}
• Interest Rate: {rate}% per annum
• Tenure: {tenure} months
• **Monthly EMI: ₹{result['emi']:,.2f}**
• Total Interest: ₹{result['total_interest']:,.2f}
• Total Amount: ₹{result['total_amount']:,.2f}

💡 **Tip:** Consider making prepayments to reduce interest burden.
                """
            
            elif any(word in query_lower for word in ["compound", "ci"]) and len(numbers) >= 3:
                principal = float(numbers[0])
                rate = float(numbers[1])
                time = float(numbers[2])
                
                result = self.calculator.calculate_compound_interest(principal, rate, time)
                
                return f"""
📈 **Compound Interest Calculation:**
• Principal: ₹{principal:,.0f}
• Rate: {rate}% per annum
• Time: {time} years
• **Final Amount: ₹{result['total_amount']:,.2f}**
• Interest Earned: ₹{result['interest_earned']:,.2f}

🚀 **Power of Compounding:** Your money grows exponentially over time!
                """
                
        except Exception:
            pass
        
        return None
    
    async def _rate_limited_api_call(self, messages: List[Any]) -> str:
        """Make API call with rate limiting"""
        # Ensure minimum interval between API calls
        current_time = time.time()
        time_since_last = current_time - self.last_api_call
        
        if time_since_last < self.min_interval:
            await asyncio.sleep(self.min_interval - time_since_last)
        
        try:
            response = await self.llm.ainvoke(messages)
            self.last_api_call = time.time()
            return response.content
        except Exception as e:
            error_msg = str(e)
            
            if "429" in error_msg or "quota" in error_msg.lower():
                return """
🚫 **Service Temporarily Unavailable**

I'm currently experiencing high demand. Here are some things I can help you with locally:

💳 **For EMI Calculations:** Ask "Calculate EMI for [amount] at [rate]% for [months] months"
📊 **For Compound Interest:** Ask "Calculate compound interest for [amount] at [rate]% for [years] years"
🔒 **For UPI Safety:** Ask "How to stay safe with UPI?"
🚨 **For Scam Prevention:** Ask "How to avoid financial scams?"
💰 **For Budgeting:** Ask "How to create a budget?"

Please try again in a few minutes for AI-powered responses.
                """
            else:
                return f"I encountered an error: {error_msg}. Please try a simpler question."
    
    async def process_query(self, user_query: str) -> str:
        """Process query with local fallbacks and quota management"""
        try:
            # First, try local calculation
            calc_result = self._extract_calculation_request(user_query)
            if calc_result:
                return calc_result
            
            # Then, try local knowledge base
            local_response = self._get_local_response(user_query)
            if local_response:
                return local_response
            
            # Finally, use AI with rate limiting (only for complex queries)
            system_prompt = "You are a helpful financial advisor. Give brief, practical advice in 2-3 sentences."
            
            messages = [
                SystemMessage(content=system_prompt),
                HumanMessage(content=user_query)
            ]
            
            response = await self._rate_limited_api_call(messages)
            
            # Update history (keep minimal)
            self.chat_history.append((user_query, response))
            if len(self.chat_history) > 3:
                self.chat_history = self.chat_history[-2:]
            
            return response
            
        except Exception as e:
            return f"I encountered an error: {str(e)}. Please try again with a simpler question."
    
    def clear_history(self):
        """Clear chat history"""
        self.chat_history = []
