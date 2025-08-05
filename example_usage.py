#!/usr/bin/env python3
"""
Example usage of the Financial Literacy Agent
Demonstrates how to use the agent programmatically
"""

import asyncio
import json
from financial_agent import FinancialLiteracyAgent
from financial_tools import FinancialCalculator, FinancialValidator, FinancialDataRetriever

async def example_queries():
    """Example queries to test the agent"""
    
    # Initialize the agent (requires API key)
    try:
        agent = FinancialLiteracyAgent()
        print("✅ Agent initialized successfully")
    except Exception as e:
        print(f"❌ Agent initialization failed: {e}")
        print("Please set your GOOGLE_API_KEY in the .env file")
        return
    
    # Example queries
    queries = [
        "How do I use UPI safely?",
        "What are the current scam alerts?",
        "Explain compound interest with examples",
        "Help me create a budget for 50000 monthly income",
        "Calculate EMI for 500000 loan at 10.5% for 20 years"
    ]
    
    print("\n🤖 Testing Agent Queries")
    print("=" * 50)
    
    for i, query in enumerate(queries, 1):
        print(f"\n📝 Query {i}: {query}")
        print("-" * 30)
        
        try:
            response = await agent.process_query(query)
            print(f"💡 Response: {response[:200]}...")
        except Exception as e:
            print(f"❌ Error: {e}")

def example_calculations():
    """Example financial calculations"""
    
    print("\n🧮 Financial Calculations Examples")
    print("=" * 50)
    
    # EMI Calculation
    print("\n📊 EMI Calculation")
    emi_result = FinancialCalculator.calculate_emi(500000, 10.5, 240)
    print(f"Loan Amount: ₹5,00,000")
    print(f"Interest Rate: 10.5%")
    print(f"Tenure: 20 years")
    print(f"Monthly EMI: ₹{emi_result['emi']:,.2f}")
    print(f"Total Interest: ₹{emi_result['total_interest']:,.2f}")
    print(f"Total Payment: ₹{emi_result['total_payment']:,.2f}")
    
    # Compound Interest
    print("\n📈 Compound Interest Calculation")
    ci_result = FinancialCalculator.calculate_compound_interest(10000, 8, 5)
    print(f"Principal: ₹10,000")
    print(f"Interest Rate: 8%")
    print(f"Time: 5 years")
    print(f"Total Amount: ₹{ci_result['total_amount']:,.2f}")
    print(f"Interest Earned: ₹{ci_result['interest']:,.2f}")
    
    # Budget Allocation
    print("\n💰 Budget Allocation (50-30-20 Rule)")
    budget_result = FinancialCalculator.calculate_budget_allocation(50000)
    print(f"Monthly Income: ₹50,000")
    print(f"Needs (50%): ₹{budget_result['needs']:,.2f}")
    print(f"Wants (30%): ₹{budget_result['wants']:,.2f}")
    print(f"Savings (20%): ₹{budget_result['savings']:,.2f}")
    
    # Emergency Fund
    print("\n🆘 Emergency Fund Calculation")
    emergency_result = FinancialCalculator.calculate_emergency_fund(25000, 6)
    print(f"Monthly Expenses: ₹25,000")
    print(f"Emergency Fund Needed: ₹{emergency_result['emergency_fund']:,.2f}")
    print(f"Monthly Savings Needed: ₹{emergency_result['monthly_savings_needed']:,.2f}")

def example_validation():
    """Example validation tests"""
    
    print("\n✅ Validation Examples")
    print("=" * 50)
    
    # UPI ID validation
    upi_ids = ["user@okicici", "invalid.upi", "test@bank"]
    print("\n🔍 UPI ID Validation")
    for upi_id in upi_ids:
        is_valid = FinancialValidator.validate_upi_id(upi_id)
        status = "✅ Valid" if is_valid else "❌ Invalid"
        print(f"{upi_id}: {status}")
    
    # Mobile number validation
    mobile_numbers = ["9876543210", "1234567890", "8765432109"]
    print("\n📱 Mobile Number Validation")
    for mobile in mobile_numbers:
        is_valid = FinancialValidator.validate_mobile_number(mobile)
        status = "✅ Valid" if is_valid else "❌ Invalid"
        print(f"{mobile}: {status}")
    
    # PAN validation
    pan_numbers = ["ABCDE1234F", "INVALID", "WXYZA5678B"]
    print("\n🆔 PAN Card Validation")
    for pan in pan_numbers:
        is_valid = FinancialValidator.validate_pan_card(pan)
        status = "✅ Valid" if is_valid else "❌ Invalid"
        print(f"{pan}: {status}")

async def example_data_retrieval():
    """Example data retrieval"""
    
    print("\n📚 Data Retrieval Examples")
    print("=" * 50)
    
    retriever = FinancialDataRetriever()
    
    # Get UPI information
    print("\n💳 UPI Information")
    upi_data = await retriever.get_upi_information()
    if "error" not in upi_data:
        print(f"Features: {len(upi_data['what_is_upi']['features'])} features")
        print(f"Safety tips: {len(upi_data['what_is_upi']['safety_tips'])} tips")
        print(f"Common scams: {len(upi_data['common_scams'])} scams listed")
    else:
        print(f"Error: {upi_data['error']}")
    
    # Get scam alerts
    print("\n🚨 Scam Alerts")
    scam_data = await retriever.get_scam_alerts()
    if "error" not in scam_data:
        print(f"Current alerts: {len(scam_data['current_alerts'])} alerts")
        print(f"Red flags: {len(scam_data['red_flags'])} flags")
        print(f"Safety measures: {len(scam_data['safety_measures'])} measures")
    else:
        print(f"Error: {scam_data['error']}")
    
    # Get interest rates
    print("\n📊 Interest Rates")
    rates_data = await retriever.get_interest_rates_info()
    if "error" not in rates_data:
        print(f"Current rates: {len(rates_data['current_rates'])} rate types")
        print(f"Understanding: {len(rates_data['understanding_rates'])} concepts")
        print(f"Tips: {len(rates_data['tips'])} tips")
    else:
        print(f"Error: {rates_data['error']}")

def main():
    """Run all examples"""
    
    print("🚀 Financial Literacy Agent - Example Usage")
    print("=" * 60)
    
    # Run calculations example
    example_calculations()
    
    # Run validation example
    example_validation()
    
    # Run data retrieval example
    asyncio.run(example_data_retrieval())
    
    # Run agent queries example (requires API key)
    print("\n" + "=" * 60)
    print("🤖 Agent Query Examples (requires API key)")
    print("=" * 60)
    asyncio.run(example_queries())
    
    print("\n" + "=" * 60)
    print("✅ Example usage completed!")
    print("\n📝 To run the full application:")
    print("1. Set your GOOGLE_API_KEY in the .env file")
    print("2. Run: streamlit run app.py")

if __name__ == "__main__":
    main() 