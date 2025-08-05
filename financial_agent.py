import asyncio
import json
from typing import Dict, List, Any, Optional, TypedDict
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.graph import StateGraph, END
from langchain_core.tools import tool
from config import Config
from financial_tools import FinancialDataRetriever, FinancialCalculator, FinancialValidator

# Configuration will be validated when agent is initialized

class ContextManager:
    """Manages conversation context to prevent token limit exhaustion"""
    
    def __init__(self, max_tokens=2048, context_window=0.7):
        self.max_tokens = max_tokens
        self.context_window = int(max_tokens * context_window)  # Reserve 70% for context
        self.system_prompt_tokens = 200  # Estimated system prompt tokens
        
    def estimate_tokens(self, text: str) -> int:
        """Rough token estimation (1 token ≈ 4 characters)"""
        return len(text) // 4
    
    def truncate_messages(self, messages: List[Any], query: str) -> List[Any]:
        """Intelligently truncate message history to fit within token limits"""
        query_tokens = self.estimate_tokens(query)
        available_tokens = self.context_window - self.system_prompt_tokens - query_tokens
        
        if available_tokens <= 0:
            return []  # No room for history
        
        # Keep recent messages that fit within available tokens
        truncated_messages = []
        current_tokens = 0
        
        # Process messages in reverse order (most recent first)
        for message in reversed(messages):
            message_tokens = self.estimate_tokens(str(message.content))
            if current_tokens + message_tokens <= available_tokens:
                truncated_messages.insert(0, message)
                current_tokens += message_tokens
            else:
                break
        
        return truncated_messages
    
    def optimize_system_prompt(self, topic: str) -> str:
        """Generate optimized system prompt based on topic"""
        base_prompt = "You are a financial literacy expert."
        
        topic_prompts = {
            "UPI": "Focus on UPI payments, safety, and digital transactions.",
            "scams": "Focus on fraud prevention and scam awareness.",
            "interest_rates": "Focus on interest calculations and loan advice.",
            "budgeting": "Focus on budget planning and expense management.",
            "personal_finance": "Focus on comprehensive financial planning."
        }
        
        specific_prompt = topic_prompts.get(topic, "Provide comprehensive financial guidance.")
        return f"{base_prompt} {specific_prompt} Be concise and practical."
    
    def summarize_conversation(self, messages: List[Any]) -> str:
        """Create a summary of conversation history"""
        if not messages:
            return ""
        
        # Extract key points from conversation
        key_points = []
        for msg in messages[-6:]:  # Last 6 messages
            if hasattr(msg, 'content') and len(msg.content) > 50:
                # Extract first sentence or key phrase
                content = msg.content[:100] + "..." if len(msg.content) > 100 else msg.content
                key_points.append(content)
        
        return "Previous context: " + " | ".join(key_points) if key_points else ""

class AgentState(TypedDict):
    """State for the financial literacy agent"""
    messages: List[Any]
    user_query: str
    current_topic: Optional[str]
    financial_data: Optional[Dict[str, Any]]
    calculations: Optional[Dict[str, Any]]
    recommendations: Optional[List[str]]
    next_action: Optional[str]

class FinancialLiteracyAgent:
    """Main financial literacy agent using LangGraph and Gemini"""
    
    def __init__(self):
        # Validate configuration
        Config.validate_config()
        
        self.llm = ChatGoogleGenerativeAI(
            model=Config.MODEL_NAME,
            google_api_key=Config.GOOGLE_API_KEY,
            temperature=Config.TEMPERATURE,
            max_tokens=Config.MAX_TOKENS
        )
        
        self.data_retriever = FinancialDataRetriever()
        self.calculator = FinancialCalculator()
        self.validator = FinancialValidator()
        self.context_manager = ContextManager(Config.MAX_TOKENS)
        
        # Initialize the graph
        self.graph = self._create_graph()
        self.app = self.graph.compile()
    
    def _create_graph(self) -> StateGraph:
        """Create the LangGraph workflow"""
        
        # Define the nodes
        workflow = StateGraph(AgentState)
        
        # Add nodes
        workflow.add_node("analyze_query", self._analyze_user_query)
        workflow.add_node("retrieve_data", self._retrieve_financial_data)
        workflow.add_node("perform_calculations", self._perform_calculations)
        workflow.add_node("generate_response", self._generate_response)
        workflow.add_node("validate_inputs", self._validate_inputs)
        
        # Define the edges
        workflow.set_entry_point("analyze_query")
        
        workflow.add_edge("analyze_query", "validate_inputs")
        workflow.add_edge("validate_inputs", "retrieve_data")
        workflow.add_edge("retrieve_data", "perform_calculations")
        workflow.add_edge("perform_calculations", "generate_response")
        workflow.add_edge("generate_response", END)
        
        return workflow
    
    async def _analyze_user_query(self, state: AgentState) -> AgentState:
        """Analyze user query to determine topic and required actions"""
        try:
            query = state["user_query"]
            
            # System prompt for analysis
            system_prompt = """
            You are a financial literacy expert. Analyze the user's query and determine:
            1. The main financial topic (UPI, scams, interest rates, budgeting, personal finance)
            2. What specific information or calculations are needed
            3. Any validation required for user inputs
            
            Respond with a JSON object containing:
            - topic: the main financial topic
            - required_data: list of data types needed
            - calculations_needed: list of calculations required
            - validation_required: list of inputs to validate
            """
            
            messages = [
                SystemMessage(content=system_prompt),
                HumanMessage(content=f"Analyze this query: {query}")
            ]
            
            response = await self.llm.ainvoke(messages)
            
            # Parse the response
            try:
                analysis = json.loads(response.content)
            except:
                # Fallback analysis
                analysis = self._fallback_analysis(query)
            
            state["current_topic"] = analysis.get("topic")
            state["next_action"] = "retrieve_data"
            
            return state
            
        except Exception as e:
            state["current_topic"] = "general"
            state["next_action"] = "retrieve_data"
            return state
    
    def _fallback_analysis(self, query: str) -> Dict[str, Any]:
        """Fallback analysis when JSON parsing fails"""
        query_lower = query.lower()
        
        if any(word in query_lower for word in ["upi", "payment", "transfer"]):
            return {"topic": "UPI", "required_data": ["upi_info"], "calculations_needed": [], "validation_required": []}
        elif any(word in query_lower for word in ["scam", "fraud", "alert"]):
            return {"topic": "scams", "required_data": ["scam_alerts"], "calculations_needed": [], "validation_required": []}
        elif any(word in query_lower for word in ["interest", "rate", "loan"]):
            return {"topic": "interest_rates", "required_data": ["interest_rates"], "calculations_needed": ["emi", "compound_interest"], "validation_required": []}
        elif any(word in query_lower for word in ["budget", "expense", "saving"]):
            return {"topic": "budgeting", "required_data": ["budgeting_tools"], "calculations_needed": ["budget_allocation"], "validation_required": []}
        else:
            return {"topic": "personal_finance", "required_data": ["finance_guide"], "calculations_needed": [], "validation_required": []}
    
    async def _validate_inputs(self, state: AgentState) -> AgentState:
        """Validate any user inputs if required"""
        try:
            query = state["user_query"]
            
            # Extract potential validation targets
            validation_targets = []
            
            # Check for UPI ID
            import re
            upi_pattern = r'[a-zA-Z0-9._-]+@[a-zA-Z]{2,}'
            upi_matches = re.findall(upi_pattern, query)
            if upi_matches:
                validation_targets.extend([("upi_id", upi_id) for upi_id in upi_matches])
            
            # Check for mobile numbers
            mobile_pattern = r'\b[6-9]\d{9}\b'
            mobile_matches = re.findall(mobile_pattern, query)
            if mobile_matches:
                validation_targets.extend([("mobile", mobile) for mobile in mobile_matches])
            
            # Check for PAN
            pan_pattern = r'\b[A-Z]{5}[0-9]{4}[A-Z]{1}\b'
            pan_matches = re.findall(pan_pattern, query)
            if pan_matches:
                validation_targets.extend([("pan", pan) for pan in pan_matches])
            
            # Perform validations
            validation_results = {}
            for validation_type, value in validation_targets:
                if validation_type == "upi_id":
                    validation_results[value] = self.validator.validate_upi_id(value)
                elif validation_type == "mobile":
                    validation_results[value] = self.validator.validate_mobile_number(value)
                elif validation_type == "pan":
                    validation_results[value] = self.validator.validate_pan_card(value)
            
            state["validation_results"] = validation_results
            return state
            
        except Exception as e:
            state["validation_results"] = {}
            return state
    
    async def _retrieve_financial_data(self, state: AgentState) -> AgentState:
        """Retrieve relevant financial data based on the topic"""
        try:
            topic = state.get("current_topic", "general")
            
            data = {}
            
            if topic == "UPI":
                data["upi_info"] = await self.data_retriever.get_upi_information()
            elif topic == "scams":
                data["scam_alerts"] = await self.data_retriever.get_scam_alerts()
            elif topic == "interest_rates":
                data["interest_rates"] = await self.data_retriever.get_interest_rates_info()
            elif topic == "budgeting":
                data["budgeting_tools"] = await self.data_retriever.get_budgeting_tools()
            elif topic == "personal_finance":
                data["finance_guide"] = await self.data_retriever.get_personal_finance_guide()
            else:
                # Retrieve all data for general queries
                data["upi_info"] = await self.data_retriever.get_upi_information()
                data["scam_alerts"] = await self.data_retriever.get_scam_alerts()
                data["interest_rates"] = await self.data_retriever.get_interest_rates_info()
                data["budgeting_tools"] = await self.data_retriever.get_budgeting_tools()
                data["finance_guide"] = await self.data_retriever.get_personal_finance_guide()
            
            state["financial_data"] = data
            return state
            
        except Exception as e:
            state["financial_data"] = {"error": f"Failed to retrieve data: {str(e)}"}
            return state
    
    async def _perform_calculations(self, state: AgentState) -> AgentState:
        """Perform financial calculations if needed"""
        try:
            query = state["user_query"]
            calculations = {}
            
            # Extract numbers for calculations
            import re
            numbers = re.findall(r'\d+(?:\.\d+)?', query)
            
            if "emi" in query.lower() or "loan" in query.lower():
                if len(numbers) >= 3:
                    principal = float(numbers[0])
                    rate = float(numbers[1])
                    tenure = int(numbers[2])
                    calculations["emi"] = self.calculator.calculate_emi(principal, rate, tenure)
            
            if "compound" in query.lower() or "interest" in query.lower():
                if len(numbers) >= 3:
                    principal = float(numbers[0])
                    rate = float(numbers[1])
                    time = float(numbers[2])
                    calculations["compound_interest"] = self.calculator.calculate_compound_interest(principal, rate, time)
            
            if "budget" in query.lower() and "income" in query.lower():
                if numbers:
                    income = float(numbers[0])
                    calculations["budget_allocation"] = self.calculator.calculate_budget_allocation(income)
            
            if "emergency" in query.lower() and "expense" in query.lower():
                if numbers:
                    monthly_expense = float(numbers[0])
                    calculations["emergency_fund"] = self.calculator.calculate_emergency_fund(monthly_expense)
            
            state["calculations"] = calculations
            return state
            
        except Exception as e:
            state["calculations"] = {"error": f"Failed to perform calculations: {str(e)}"}
            return state
    
    async def _generate_response(self, state: AgentState) -> AgentState:
        """Generate optimized response using Gemini with context management"""
        try:
            query = state["user_query"]
            topic = state.get("current_topic", "general")
            financial_data = state.get("financial_data", {})
            calculations = state.get("calculations", {})
            validation_results = state.get("validation_results", {})
            
            # Use context manager for optimized prompts
            system_prompt = self.context_manager.optimize_system_prompt(topic)
            
            # Add context summary if there's conversation history
            context_summary = ""
            if state["messages"]:
                context_summary = self.context_manager.summarize_conversation(state["messages"])
            
            # Create concise data summary
            data_summary = ""
            if financial_data:
                data_summary = f"Data available: {', '.join(financial_data.keys())}"
            if calculations:
                data_summary += f" | Calculations: {', '.join(calculations.keys())}"
            if validation_results:
                data_summary += f" | Validations: {len(validation_results)} items checked"
            
            # Build optimized prompt
            prompt_parts = [system_prompt]
            if context_summary:
                prompt_parts.append(context_summary)
            if data_summary:
                prompt_parts.append(data_summary)
            prompt_parts.append("Provide a concise, helpful response.")
            
            optimized_system_prompt = " ".join(prompt_parts)
            
            # Truncate message history to fit token limits
            truncated_messages = self.context_manager.truncate_messages(state["messages"], query)
            
            messages = [SystemMessage(content=optimized_system_prompt)]
            messages.extend(truncated_messages)
            messages.append(HumanMessage(content=query))
            
            response = await self.llm.ainvoke(messages)
            
            # Add the response to messages
            state["messages"].append(HumanMessage(content=query))
            state["messages"].append(AIMessage(content=response.content))
            
            return state
            
        except Exception as e:
            error_response = f"I apologize, but I encountered an error while processing your request: {str(e)}. Please try again or rephrase your question."
            state["messages"].append(HumanMessage(content=state["user_query"]))
            state["messages"].append(AIMessage(content=error_response))
            return state
    
    async def process_query(self, user_query: str) -> str:
        """Process a user query and return the response"""
        try:
            # Initialize state
            initial_state = AgentState(
                messages=[],
                user_query=user_query,
                current_topic=None,
                financial_data=None,
                calculations=None,
                recommendations=None,
                next_action=None
            )
            
            # Run the graph
            final_state = await self.app.ainvoke(initial_state)
            
            # Return the last AI message
            if final_state["messages"]:
                return final_state["messages"][-1].content
            else:
                return "I apologize, but I couldn't generate a response. Please try again."
                
        except Exception as e:
            return f"An error occurred: {str(e)}. Please check your configuration and try again."

# Create tools for the agent
@tool
async def get_upi_guide() -> str:
    """Get comprehensive UPI usage guide and safety tips"""
    retriever = FinancialDataRetriever()
    data = await retriever.get_upi_information()
    return json.dumps(data, indent=2)

@tool
async def get_scam_alerts() -> str:
    """Get latest scam alerts and prevention tips"""
    retriever = FinancialDataRetriever()
    data = await retriever.get_scam_alerts()
    return json.dumps(data, indent=2)

@tool
async def calculate_emi(principal: float, rate: float, tenure_months: int) -> str:
    """Calculate EMI for loans"""
    result = FinancialCalculator.calculate_emi(principal, rate, tenure_months)
    return json.dumps(result, indent=2)

@tool
async def calculate_compound_interest(principal: float, rate: float, time: float) -> str:
    """Calculate compound interest"""
    result = FinancialCalculator.calculate_compound_interest(principal, rate, time)
    return json.dumps(result, indent=2)

@tool
async def validate_upi_id(upi_id: str) -> str:
    """Validate UPI ID format"""
    is_valid = FinancialValidator.validate_upi_id(upi_id)
    return json.dumps({"upi_id": upi_id, "is_valid": is_valid}, indent=2)

@tool
async def get_budgeting_tools() -> str:
    """Get budgeting tools and templates"""
    retriever = FinancialDataRetriever()
    data = await retriever.get_budgeting_tools()
    return json.dumps(data, indent=2)

@tool
async def get_personal_finance_guide() -> str:
    """Get comprehensive personal finance management guide"""
    retriever = FinancialDataRetriever()
    data = await retriever.get_personal_finance_guide()
    return json.dumps(data, indent=2) 