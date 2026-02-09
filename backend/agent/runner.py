"""
Runner module for the AI agent.
"""
from backend.agent.agent import create_agent
from typing import List, Dict, Any


async def run_agent(messages: List[Dict[str, str]], user_id: str) -> Dict[str, Any]:
    """
    Run the agent with the given messages and return the response.
    
    Args:
        messages: List of message dicts with 'role' and 'content' keys
        user_id: The user ID for task operations
    
    Returns:
        Dict containing 'response' and optional 'tool_calls'
    """
    try:
        agent, client = create_agent()
        
        # Check if it's a mock agent
        if hasattr(agent, 'id') and agent.id == "mock-assistant-id":
            # Return a mock response for development
            return {
                "response": f"I received your message. User ID: {user_id}. This is a mock response since no OpenAI API key is configured.",
                "tool_calls": []
            }
        
        # For real OpenAI agent, we would use the agent and client here
        # This is a placeholder for the actual implementation
        return {
            "response": "Agent response placeholder",
            "tool_calls": []
        }
    except Exception as e:
        print(f"Error running agent: {str(e)}")
        return {
            "response": f"I encountered an error: {str(e)}",
            "tool_calls": []
        }
