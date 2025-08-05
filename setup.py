#!/usr/bin/env python3
"""
Setup script for Financial Literacy Agent
Automates the installation and configuration process
"""

import os
import sys
import subprocess
import platform
from pathlib import Path

def print_banner():
    """Print setup banner"""
    print("=" * 60)
    print("💰 Financial Literacy Agent - Setup")
    print("=" * 60)
    print("AI-powered financial literacy assistant")
    print("Built with Python, LangGraph, and Gemini API")
    print("=" * 60)

def check_python_version():
    """Check if Python version is compatible"""
    print("🔍 Checking Python version...")
    
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print(f"❌ Python {version.major}.{version.minor} detected")
        print("   Python 3.8 or higher is required")
        return False
    
    print(f"✅ Python {version.major}.{version.minor}.{version.micro} detected")
    return True

def install_dependencies():
    """Install required dependencies"""
    print("\n📦 Installing dependencies...")
    
    try:
        # Check if requirements.txt exists
        if not os.path.exists("requirements.txt"):
            print("❌ requirements.txt not found")
            return False
        
        # Install dependencies
        result = subprocess.run([
            sys.executable, "-m", "pip", "install", "-r", "requirements.txt"
        ], capture_output=True, text=True)
        
        if result.returncode == 0:
            print("✅ Dependencies installed successfully")
            return True
        else:
            print(f"❌ Installation failed: {result.stderr}")
            return False
            
    except Exception as e:
        print(f"❌ Installation error: {e}")
        return False

def create_env_file():
    """Create .env file if it doesn't exist"""
    print("\n🔧 Setting up environment configuration...")
    
    env_file = Path(".env")
    
    if env_file.exists():
        print("✅ .env file already exists")
        return True
    
    # Create .env file with template
    env_content = """# Financial Literacy Agent Configuration
# Get your API key from: https://makersuite.google.com/app/apikey

GOOGLE_API_KEY=your_gemini_api_key_here
MODEL_NAME=gemini-pro
MAX_TOKENS=2048
TEMPERATURE=0.7

# Financial Data Sources (optional)
RBI_API_URL=https://www.rbi.org.in/
UPI_GOV_URL=https://www.npci.org.in/
SCAM_ALERT_URL=https://www.cybercrime.gov.in/
"""
    
    try:
        with open(env_file, "w") as f:
            f.write(env_content)
        print("✅ .env file created")
        print("⚠️  Please add your GOOGLE_API_KEY to the .env file")
        return True
    except Exception as e:
        print(f"❌ Failed to create .env file: {e}")
        return False

def run_tests():
    """Run setup tests"""
    print("\n🧪 Running setup tests...")
    
    try:
        result = subprocess.run([
            sys.executable, "test_setup.py"
        ], capture_output=True, text=True)
        
        if result.returncode == 0:
            print("✅ Setup tests passed")
            return True
        else:
            print(f"⚠️  Some tests failed: {result.stderr}")
            return False
            
    except Exception as e:
        print(f"❌ Test execution failed: {e}")
        return False

def show_next_steps():
    """Show next steps to the user"""
    print("\n" + "=" * 60)
    print("🎉 Setup completed!")
    print("=" * 60)
    
    print("\n📝 Next steps:")
    print("1. Get your Gemini API key:")
    print("   - Visit: https://makersuite.google.com/app/apikey")
    print("   - Create a new API key")
    print("   - Add it to the .env file")
    
    print("\n2. Test the setup:")
    print("   python test_setup.py")
    
    print("\n3. Run the application:")
    print("   streamlit run app.py")
    
    print("\n4. Try example usage:")
    print("   python example_usage.py")
    
    print("\n📚 Documentation:")
    print("   - README.md - Complete setup and usage guide")
    print("   - app.py - Main application")
    print("   - financial_agent.py - Core agent logic")
    print("   - financial_tools.py - Financial calculations and tools")

def main():
    """Main setup function"""
    print_banner()
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Install dependencies
    if not install_dependencies():
        print("\n❌ Setup failed during dependency installation")
        sys.exit(1)
    
    # Create .env file
    if not create_env_file():
        print("\n❌ Setup failed during environment configuration")
        sys.exit(1)
    
    # Run tests
    run_tests()
    
    # Show next steps
    show_next_steps()
    
    print("\n🚀 Happy learning about financial literacy!")

if __name__ == "__main__":
    main() 