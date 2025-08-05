import asyncio
import json
from typing import Dict, List, Any, Optional
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from config import Config
from financial_tools import FinancialCalculator, FinancialValidator

class FastFinancialAgent:
    """Fast, simplified financial literacy agent"""
    
    def __init__(self):
        Config.validate_config()
        
        self.llm = ChatGoogleGenerativeAI(
            model=Config.MODEL_NAME,
            google_api_key=Config.GOOGLE_API_KEY,
            temperature=0.3,  # Lower temperature for faster responses
            max_tokens=1024   # Reduced tokens for speed
        )
        
        self.calculator = FinancialCalculator()
        self.validator = FinancialValidator()
        self.chat_history = []
    
    def _get_system_prompt(self, query: str) -> str:
        """Get optimized system prompt based on query keywords"""
        query_lower = query.lower()
        
        if any(word in query_lower for word in ["emi", "loan", "interest", "calculate"]):
            return "You are a financial calculator expert. Provide quick, accurate calculations and brief explanations."
        elif any(word in query_lower for word in ["upi", "payment", "transfer"]):
            return "You are a UPI and digital payments expert. Provide quick safety tips and guidance."
        elif any(word in query_lower for word in ["scam", "fraud", "safe"]):
            return "You are a financial security expert. Provide quick scam prevention tips."
        elif any(word in query_lower for word in ["budget", "save", "expense"]):
            return "You are a budgeting expert. Provide quick budgeting advice and tips."
        else:
            return "You are a financial literacy expert. Provide quick, practical financial advice."
    
    def _extract_numbers(self, query: str) -> Dict[str, float]:
        """Extract numbers from query for calculations"""
        import re
        numbers = re.findall(r'\d+(?:\.\d+)?', query)
        result = {}
        
        if len(numbers) >= 3:  # Likely EMI calculation
            result['principal'] = float(numbers[0])
            result['rate'] = float(numbers[1])
            result['tenure'] = float(numbers[2])
        elif len(numbers) >= 2:  # Likely simple interest
            result['amount'] = float(numbers[0])
            result['rate'] = float(numbers[1])
            
        return result
    
    def _perform_quick_calculation(self, query: str) -> str:
        """Perform quick calculations if numbers are detected"""
        numbers = self._extract_numbers(query)
        query_lower = query.lower()
        
        try:
            if "emi" in query_lower and len(numbers) >= 3:
                result = self.calculator.calculate_emi(
                    numbers['principal'], 
                    numbers['rate'], 
                    int(numbers['tenure'])
                )
                return f"EMI: ₹{result['emi']:,.2f}, Total Interest: ₹{result['total_interest']:,.2f}"
            
            elif "compound" in query_lower and len(numbers) >= 3:
                result = self.calculator.calculate_compound_interest(
                    numbers.get('amount', numbers.get('principal', 0)),
                    numbers['rate'],
                    numbers.get('tenure', numbers.get('time', 1))
                )
                return f"Final Amount: ₹{result['total_amount']:,.2f}, Interest Earned: ₹{result['interest_earned']:,.2f}"
                
        except Exception:
            pass
        
        return ""
    
    async def process_query(self, user_query: str) -> str:
        """Process query with optimized speed"""
        try:
            # Quick calculation check
            calc_result = self._perform_quick_calculation(user_query)
            
            # Get optimized system prompt
            system_prompt = self._get_system_prompt(user_query)
            
            # Add calculation result to prompt if available
            if calc_result:
                system_prompt += f" Calculation result: {calc_result}"
            
            # Keep only last 2 messages for context (speed optimization)
            recent_history = self.chat_history[-4:] if len(self.chat_history) > 4 else self.chat_history
            
            # Build messages
            messages = [SystemMessage(content=system_prompt)]
            messages.extend(recent_history)
            messages.append(HumanMessage(content=user_query))
            
            # Get response
            response = await self.llm.ainvoke(messages)
            
            # Update history (keep it short)
            self.chat_history.append(HumanMessage(content=user_query))
            self.chat_history.append(AIMessage(content=response.content))
            
            # Keep history manageable
            if len(self.chat_history) > 10:
                self.chat_history = self.chat_history[-6:]
            
            return response.content
            
        except Exception as e:
            return f"I encountered an error: {str(e)}. Please try again with a simpler question."
    
    def clear_history(self):
        """Clear chat history for fresh start"""
        self.chat_history = []
