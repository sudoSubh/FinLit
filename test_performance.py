import asyncio
import time
from fast_agent import FastFinancialAgent

async def test_fast_agent():
    """Test the fast agent performance"""
    agent = FastFinancialAgent()
    
    test_queries = [
        "Calculate EMI for loan of 500000 at 10% for 60 months",
        "How to stay safe from UPI scams?",
        "What is compound interest?",
        "Help me create a monthly budget",
        "Is 9876543210@paytm a valid UPI ID?"
    ]
    
    print("🚀 Testing Fast Financial Agent Performance...\n")
    
    total_time = 0
    for i, query in enumerate(test_queries, 1):
        print(f"Query {i}: {query}")
        
        start_time = time.time()
        response = await agent.process_query(query)
        end_time = time.time()
        
        response_time = end_time - start_time
        total_time += response_time
        
        print(f"⏱️  Response time: {response_time:.2f} seconds")
        print(f"📝 Response: {response[:100]}...")
        print("-" * 50)
    
    avg_time = total_time / len(test_queries)
    print(f"\n📊 Performance Summary:")
    print(f"Total queries: {len(test_queries)}")
    print(f"Total time: {total_time:.2f} seconds")
    print(f"Average response time: {avg_time:.2f} seconds")
    print(f"🎯 Target: < 3 seconds per query")
    print(f"✅ Status: {'PASSED' if avg_time < 3 else 'NEEDS OPTIMIZATION'}")

if __name__ == "__main__":
    asyncio.run(test_fast_agent())
