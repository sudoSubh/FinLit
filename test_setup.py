#!/usr/bin/env python3
"""
Test script for Financial Literacy Agent
Verifies setup and basic functionality
"""

import asyncio
import sys
import os
from datetime import datetime

def test_imports():
    """Test if all required modules can be imported"""
    print("🔍 Testing imports...")
    
    try:
        import streamlit
        print("✅ Streamlit imported successfully")
    except ImportError as e:
        print(f"❌ Streamlit import failed: {e}")
        return False
    
    try:
        import langchain
        print("✅ LangChain imported successfully")
    except ImportError as e:
        print(f"❌ LangChain import failed: {e}")
        return False
    
    try:
        import langchain_google_genai
        print("✅ LangChain Google GenAI imported successfully")
    except ImportError as e:
        print(f"❌ LangChain Google GenAI import failed: {e}")
        return False
    
    try:
        import langgraph
        print("✅ LangGraph imported successfully")
    except ImportError as e:
        print(f"❌ LangGraph import failed: {e}")
        return False
    
    try:
        import plotly
        print("✅ Plotly imported successfully")
    except ImportError as e:
        print(f"❌ Plotly import failed: {e}")
        return False
    
    try:
        import pandas
        print("✅ Pandas imported successfully")
    except ImportError as e:
        print(f"❌ Pandas import failed: {e}")
        return False
    
    return True

def test_config():
    """Test configuration loading"""
    print("\n🔍 Testing configuration...")
    
    try:
        from config import Config
        print("✅ Config module imported successfully")
        
        # Test config validation
        try:
            Config.validate_config()
            print("✅ Configuration validation passed")
        except ValueError as e:
            print(f"⚠️  Configuration warning: {e}")
            print("   This is expected if GOOGLE_API_KEY is not set")
        
        return True
    except Exception as e:
        print(f"❌ Config test failed: {e}")
        return False

def test_financial_tools():
    """Test financial tools functionality"""
    print("\n🔍 Testing financial tools...")
    
    try:
        from financial_tools import FinancialCalculator, FinancialValidator
        
        # Test calculator
        result = FinancialCalculator.calculate_emi(100000, 10, 60)
        if result and 'emi' in result:
            print("✅ EMI calculator working")
        else:
            print("❌ EMI calculator failed")
            return False
        
        # Test validator
        is_valid = FinancialValidator.validate_upi_id("test@upi")
        if isinstance(is_valid, bool):
            print("✅ UPI validator working")
        else:
            print("❌ UPI validator failed")
            return False
        
        return True
    except Exception as e:
        print(f"❌ Financial tools test failed: {e}")
        return False

def test_agent_initialization():
    """Test agent initialization (without API key)"""
    print("\n🔍 Testing agent initialization...")
    
    try:
        from financial_agent import FinancialLiteracyAgent
        
        # This should fail without API key, but we can test the class structure
        print("✅ Agent class imported successfully")
        
        # Test if we can create the class (it will fail at LLM initialization)
        try:
            agent = FinancialLiteracyAgent()
            print("✅ Agent initialization successful")
        except Exception as e:
            if "GOOGLE_API_KEY" in str(e) or "API key" in str(e):
                print("⚠️  Agent initialization failed (expected without API key)")
                print("   This is normal - you need to set GOOGLE_API_KEY")
            else:
                print(f"❌ Agent initialization failed: {e}")
                return False
        
        return True
    except Exception as e:
        print(f"❌ Agent test failed: {e}")
        return False

def test_app_structure():
    """Test if the Streamlit app can be imported"""
    print("\n🔍 Testing app structure...")
    
    try:
        # Test if we can import the main app functions
        import app
        print("✅ App module imported successfully")
        
        # Test if main functions exist
        if hasattr(app, 'main'):
            print("✅ Main function exists")
        else:
            print("❌ Main function not found")
            return False
        
        if hasattr(app, 'create_main_content'):
            print("✅ Content creation function exists")
        else:
            print("❌ Content creation function not found")
            return False
        
        return True
    except Exception as e:
        print(f"❌ App structure test failed: {e}")
        return False

def run_basic_calculations():
    """Run basic financial calculations"""
    print("\n🔍 Testing basic calculations...")
    
    try:
        from financial_tools import FinancialCalculator
        
        # Test EMI calculation
        emi_result = FinancialCalculator.calculate_emi(500000, 10.5, 240)
        print(f"✅ EMI calculation: ₹{emi_result['emi']:,.2f} for ₹5L loan at 10.5% for 20 years")
        
        # Test compound interest
        ci_result = FinancialCalculator.calculate_compound_interest(10000, 8, 5)
        print(f"✅ Compound interest: ₹{ci_result['total_amount']:,.2f} from ₹10K at 8% for 5 years")
        
        # Test budget allocation
        budget_result = FinancialCalculator.calculate_budget_allocation(50000)
        print(f"✅ Budget allocation: Needs ₹{budget_result['needs']:,.2f}, Wants ₹{budget_result['wants']:,.2f}, Savings ₹{budget_result['savings']:,.2f}")
        
        return True
    except Exception as e:
        print(f"❌ Basic calculations failed: {e}")
        return False

def main():
    """Run all tests"""
    print("🚀 Financial Literacy Agent - Setup Test")
    print("=" * 50)
    print(f"Test started at: {datetime.now()}")
    print()
    
    tests = [
        ("Import Test", test_imports),
        ("Configuration Test", test_config),
        ("Financial Tools Test", test_financial_tools),
        ("Agent Test", test_agent_initialization),
        ("App Structure Test", test_app_structure),
        ("Basic Calculations Test", run_basic_calculations)
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        try:
            if test_func():
                passed += 1
            else:
                print(f"❌ {test_name} failed")
        except Exception as e:
            print(f"❌ {test_name} failed with exception: {e}")
    
    print("\n" + "=" * 50)
    print(f"📊 Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! Your setup is ready.")
        print("\n📝 Next steps:")
        print("1. Set your GOOGLE_API_KEY in the .env file")
        print("2. Run 'streamlit run app.py' to start the application")
    else:
        print("⚠️  Some tests failed. Please check the errors above.")
        print("\n🔧 Troubleshooting:")
        print("1. Make sure all dependencies are installed: pip install -r requirements.txt")
        print("2. Check if Python version is 3.8 or higher")
        print("3. Verify all files are in the correct directory")
    
    return passed == total

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1) 