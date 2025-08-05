import requests
import json
import asyncio
import aiohttp
from bs4 import BeautifulSoup
from typing import Dict, List, Optional, Any
from datetime import datetime, timedelta
import pandas as pd
import numpy as np
from config import Config

class FinancialDataRetriever:
    """Retrieves financial information from government portals and educational sources"""
    
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })
        self.cache = {}
    
    async def get_upi_information(self) -> Dict[str, Any]:
        """Retrieve UPI usage information and safety guidelines"""
        try:
            # Simulated UPI data from government sources
            upi_data = {
                "what_is_upi": {
                    "description": "Unified Payments Interface (UPI) is India's instant real-time payment system",
                    "features": [
                        "Instant money transfer between bank accounts",
                        "24x7 availability",
                        "No additional charges",
                        "Works on mobile number or UPI ID"
                    ],
                    "safety_tips": [
                        "Never share your UPI PIN with anyone",
                        "Verify the recipient details before payment",
                        "Use trusted UPI apps only",
                        "Enable transaction notifications",
                        "Keep your mobile number updated with bank"
                    ]
                },
                "how_to_use": {
                    "steps": [
                        "Download a UPI-enabled app (Google Pay, PhonePe, Paytm, etc.)",
                        "Link your bank account",
                        "Set up UPI PIN",
                        "Add beneficiary using mobile number or UPI ID",
                        "Enter amount and UPI PIN to transfer"
                    ]
                },
                "common_scams": [
                    "Fake UPI payment requests",
                    "Phishing links asking for UPI PIN",
                    "Fake customer care numbers",
                    "QR code scams"
                ]
            }
            return upi_data
        except Exception as e:
            return {"error": f"Failed to retrieve UPI information: {str(e)}"}
    
    async def get_scam_alerts(self) -> Dict[str, Any]:
        """Retrieve latest scam alerts and prevention tips"""
        try:
            scam_data = {
                "current_alerts": [
                    {
                        "type": "UPI Scam",
                        "description": "Fake payment requests with urgent messages",
                        "prevention": "Never pay to receive money, verify sender identity"
                    },
                    {
                        "type": "Investment Scam",
                        "description": "Promises of high returns with low risk",
                        "prevention": "Verify SEBI registration, avoid unrealistic returns"
                    },
                    {
                        "type": "KYC Scam",
                        "description": "Fake KYC calls asking for personal details",
                        "prevention": "Never share OTP or personal details over call"
                    }
                ],
                "red_flags": [
                    "Urgent payment requests",
                    "Promises of high returns",
                    "Requests for OTP or PIN",
                    "Pressure tactics",
                    "Unverified sources"
                ],
                "safety_measures": [
                    "Enable two-factor authentication",
                    "Use strong passwords",
                    "Verify sender identity",
                    "Check official websites",
                    "Report suspicious activities"
                ]
            }
            return scam_data
        except Exception as e:
            return {"error": f"Failed to retrieve scam alerts: {str(e)}"}
    
    async def get_interest_rates_info(self) -> Dict[str, Any]:
        """Retrieve current interest rates and explanations"""
        try:
            # Simulated interest rate data (in real implementation, fetch from RBI API)
            rates_data = {
                "current_rates": {
                    "savings_account": "2.5% - 7%",
                    "fixed_deposit_1_year": "6.5% - 8.5%",
                    "home_loan": "8.5% - 10.5%",
                    "personal_loan": "10.5% - 18%",
                    "credit_card": "36% - 48%"
                },
                "understanding_rates": {
                    "simple_interest": "Interest calculated only on principal amount",
                    "compound_interest": "Interest calculated on principal + accumulated interest",
                    "apr": "Annual Percentage Rate - total cost of borrowing",
                    "effective_rate": "Actual interest rate after compounding"
                },
                "factors_affecting_rates": [
                    "RBI repo rate",
                    "Credit score",
                    "Loan amount and tenure",
                    "Market conditions",
                    "Bank policies"
                ],
                "tips": [
                    "Compare rates across banks",
                    "Check for hidden charges",
                    "Understand compounding frequency",
                    "Consider prepayment options",
                    "Maintain good credit score"
                ]
            }
            return rates_data
        except Exception as e:
            return {"error": f"Failed to retrieve interest rates: {str(e)}"}
    
    async def get_budgeting_tools(self) -> Dict[str, Any]:
        """Provide budgeting tools and templates"""
        try:
            budgeting_data = {
                "budget_templates": {
                    "50_30_20_rule": {
                        "description": "50% needs, 30% wants, 20% savings",
                        "breakdown": {
                            "needs": ["Rent/EMI", "Utilities", "Groceries", "Transport"],
                            "wants": ["Entertainment", "Shopping", "Dining out"],
                            "savings": ["Emergency fund", "Investments", "Goals"]
                        }
                    },
                    "envelope_method": {
                        "description": "Allocate cash to different categories",
                        "categories": ["Food", "Transport", "Entertainment", "Shopping"]
                    }
                },
                "expense_tracking": {
                    "categories": [
                        "Housing", "Transportation", "Food", "Healthcare",
                        "Entertainment", "Education", "Insurance", "Savings"
                    ],
                    "tracking_tools": [
                        "Mobile apps (Mint, YNAB)",
                        "Excel spreadsheets",
                        "Traditional notebook",
                        "Bank statements"
                    ]
                },
                "savings_goals": {
                    "emergency_fund": "3-6 months of expenses",
                    "short_term": "Vacation, gadgets, home repairs",
                    "long_term": "Retirement, children's education, home"
                }
            }
            return budgeting_data
        except Exception as e:
            return {"error": f"Failed to retrieve budgeting tools: {str(e)}"}
    
    async def get_personal_finance_guide(self) -> Dict[str, Any]:
        """Comprehensive personal finance management guide"""
        try:
            finance_guide = {
                "financial_planning": {
                    "steps": [
                        "Assess current financial situation",
                        "Set clear financial goals",
                        "Create a budget",
                        "Build emergency fund",
                        "Start investing early",
                        "Review and adjust regularly"
                    ]
                },
                "investment_options": {
                    "low_risk": ["Fixed Deposits", "Government Bonds", "PPF"],
                    "medium_risk": ["Mutual Funds", "Corporate Bonds", "Real Estate"],
                    "high_risk": ["Stocks", "Cryptocurrency", "Commodities"]
                },
                "insurance_types": {
                    "life_insurance": "Protection for family in case of death",
                    "health_insurance": "Medical expense coverage",
                    "motor_insurance": "Vehicle damage and liability coverage",
                    "home_insurance": "Property and contents protection"
                },
                "tax_planning": {
                    "deductions": ["80C", "80D", "80G", "HRA", "LTA"],
                    "investment_options": ["ELSS", "PPF", "NPS", "Sukanya Samriddhi"],
                    "filing_deadline": "July 31st of assessment year"
                },
                "debt_management": {
                    "priority_order": [
                        "High-interest credit cards",
                        "Personal loans",
                        "Home loans",
                        "Student loans"
                    ],
                    "strategies": [
                        "Debt snowball method",
                        "Debt avalanche method",
                        "Debt consolidation"
                    ]
                }
            }
            return finance_guide
        except Exception as e:
            return {"error": f"Failed to retrieve personal finance guide: {str(e)}"}

class FinancialCalculator:
    """Financial calculation tools"""
    
    @staticmethod
    def calculate_compound_interest(principal: float, rate: float, time: float, 
                                 compounding_frequency: int = 1) -> Dict[str, float]:
        """Calculate compound interest"""
        rate_decimal = rate / 100
        amount = principal * (1 + rate_decimal / compounding_frequency) ** (compounding_frequency * time)
        interest = amount - principal
        return {
            "principal": principal,
            "interest": interest,
            "total_amount": amount,
            "effective_rate": ((amount / principal) ** (1 / time) - 1) * 100
        }
    
    @staticmethod
    def calculate_emi(principal: float, rate: float, tenure_months: int) -> Dict[str, float]:
        """Calculate EMI for loans"""
        monthly_rate = rate / (12 * 100)
        emi = principal * monthly_rate * (1 + monthly_rate) ** tenure_months / ((1 + monthly_rate) ** tenure_months - 1)
        total_payment = emi * tenure_months
        total_interest = total_payment - principal
        return {
            "emi": emi,
            "total_payment": total_payment,
            "total_interest": total_interest,
            "interest_percentage": (total_interest / principal) * 100
        }
    
    @staticmethod
    def calculate_budget_allocation(income: float, needs_percent: float = 50, 
                                 wants_percent: float = 30, savings_percent: float = 20) -> Dict[str, float]:
        """Calculate budget allocation using 50-30-20 rule"""
        return {
            "needs": income * needs_percent / 100,
            "wants": income * wants_percent / 100,
            "savings": income * savings_percent / 100
        }
    
    @staticmethod
    def calculate_emergency_fund(monthly_expenses: float, months: int = 6) -> Dict[str, float]:
        """Calculate required emergency fund"""
        emergency_fund = monthly_expenses * months
        return {
            "emergency_fund": emergency_fund,
            "monthly_savings_needed": emergency_fund / 12,  # Assuming 1 year to build
            "recommended_months": months
        }

class FinancialValidator:
    """Validation tools for financial data"""
    
    @staticmethod
    def validate_upi_id(upi_id: str) -> bool:
        """Validate UPI ID format"""
        import re
        pattern = r'^[a-zA-Z0-9._-]+@[a-zA-Z]{2,}$'
        return bool(re.match(pattern, upi_id))
    
    @staticmethod
    def validate_mobile_number(mobile: str) -> bool:
        """Validate Indian mobile number"""
        import re
        pattern = r'^[6-9]\d{9}$'
        return bool(re.match(pattern, mobile))
    
    @staticmethod
    def validate_pan_card(pan: str) -> bool:
        """Validate PAN card format"""
        import re
        pattern = r'^[A-Z]{5}[0-9]{4}[A-Z]{1}$'
        return bool(re.match(pattern, pan))
    
    @staticmethod
    def validate_aadhaar(aadhaar: str) -> bool:
        """Validate Aadhaar number format"""
        import re
        pattern = r'^\d{4}\s\d{4}\s\d{4}$'
        return bool(re.match(pattern, aadhaar)) 