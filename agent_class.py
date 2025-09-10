# =============================================================================
# AI AGENT IMPLEMENTATION - GOOGLE GEMINI FLASH 2.0
# =============================================================================
# This file implements an AI agent that can use tools to answer questions.
# The agent uses Google's Gemini Flash 2.0 model and can perform calculations
# and fetch stock prices through external tools.
#
# HOW IT WORKS:
# 1. User asks a question
# 2. AI analyzes the question and decides if it needs to use a tool
# 3. If a tool is needed, AI specifies which tool and what input
# 4. We execute the tool and send the result back to the AI
# 5. AI processes the tool result and either uses another tool or provides final answer
# 6. This continues until the AI has all the information it needs
#
# EXAMPLE FLOW:
# User: "What is 5 + 7 divided by 2?"
# AI: "I need to calculate this. Action: calculate, Action Input: (5 + 7) / 2"
# Tool: Returns 6.0
# AI: "The result is 6.0"

# Import required libraries
import google.generativeai as genai  # Google's AI SDK
from dotenv import load_dotenv       # For loading environment variables
import os                            # For accessing system environment
from tools import get_stock_price, calculator  # Our custom tool functions


class Agent:
    """
    The Agent class represents our AI assistant that can communicate with
    Google's Gemini Flash 2.0 model and use tools to answer questions.
    """
    
    def __init__(self):
        """
        Initialize the AI agent by setting up the connection to Google's Gemini model.
        This method:
        1. Loads environment variables (including API key)
        2. Configures the Google Generative AI client
        3. Reads the system prompt that tells the AI how to behave
        4. Creates a model instance with the system instructions
        """
        
        # Load environment variables from .env file
        # This includes our GEMINI_API_KEY
        load_dotenv()
        
        # Configure Google Generative AI with our API key
        # The API key is stored in the GEMINI_API_KEY environment variable
        genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
        
        # Read the system prompt from prompt.txt
        # This file contains instructions on how the AI should behave,
        # what tools it has access to, and how to format responses
        self.system_msg = open("prompt.txt", "r").read()
        
        # Create a GenerativeModel instance with:
        # - Model: "gemini-2.0-flash" (Google's latest fast model)
        # - System instruction: Our custom prompt that defines the AI's behavior
        self.model = genai.GenerativeModel(
            "gemini-2.0-flash",
            system_instruction=self.system_msg
        )
        
        # Initialize chat session as None - will be created on first message
        self.chat = None

    def send_message(self, message):
        """
        Send a message to the AI model and get a response.
        
        Args:
            message (str): The user's message or input to send to the AI
            
        Returns:
            str: The AI's response text
            
        This method:
        1. Creates a new chat session if this is the first message
        2. Sends the message to the AI model
        3. Returns the AI's response
        """
        
        # If this is the first message, start a new chat session
        # Google's chat sessions automatically maintain conversation history
        if self.chat is None:
            self.chat = self.model.start_chat(history=[])
        
        # Send the message to the AI model and get the response
        response = self.chat.send_message(message)
        
        # Return just the text content of the response
        return response.text




# =============================================================================
# TOOL DEFINITIONS
# =============================================================================
# This dictionary maps tool names (as strings) to their actual function implementations.
# When the AI decides to use a tool, it will specify the tool name, and we'll
# look it up here to find the corresponding function to execute.

known_tools = {
    "calculate": calculator,        # Maps "calculate" to the calculator function
    "get_stock_price": get_stock_price  # Maps "get_stock_price" to the stock price function
}


# =============================================================================
# RESPONSE PARSING FUNCTIONS
# =============================================================================

def extract_answer(response):
    """
    Parse the AI's response to extract tool usage information.
    
    The AI is instructed to format its responses in a specific way when it wants to use tools:
    - "Action: [tool_name]" - specifies which tool to use
    - "Action Input: [input]" - specifies what input to pass to the tool
    
    Args:
        response (str): The AI's response text
        
    Returns:
        tuple: (action, input) where:
            - action: The name of the tool to use (or None if no tool needed)
            - input: The input to pass to the tool (or None if no tool needed)
    """
    
    # Split the response into individual lines for processing
    lines = response.split("\n")
    
    # Initialize variables to store the extracted information
    action = None
    input = None

    # Go through each line of the response
    for line in lines:
        # Look for lines that start with "Action: "
        if "Action: " in line:
            # Extract everything after "Action: " as the tool name
            action = line.split("Action: ")[1]
            
        # Look for lines that start with "Action Input: "
        if "Action Input: " in line:
            # Extract everything after "Action Input: " as the tool input
            input = line.split("Action Input: ")[1]
    
    # Return both the action and input (or None values if not found)
    return action, input    




# =============================================================================
# MAIN AGENT LOGIC
# =============================================================================

def get_the_answer(user_input):
    """
    Main function that orchestrates the AI agent's problem-solving process.
    
    This function implements the core agent loop:
    1. Send user input to the AI
    2. Parse the AI's response to see if it wants to use a tool
    3. If a tool is needed, execute it and send the result back to the AI
    4. Repeat until the AI provides a final answer (no more tools needed)
    
    Args:
        user_input (str): The user's question or request
        
    Returns:
        str: The final answer from the AI agent
    """
    
    # Create a new AI agent instance for this conversation
    agent = Agent()
    
    # Keep track of how many iterations we've done (safety limit: 10)
    iteration = 0
    
    # Main agent loop - continue until we get a final answer or hit the limit
    while True and iteration < 10:
        print(f"\n--- Iteration {iteration} ---")
        
        # Send the current task to the AI agent
        # This could be the original user input or a tool result from a previous iteration
        task = user_input
        response = agent.send_message(task)
        
        # Display the AI's response for debugging/transparency
        print(f"\n--- Response {iteration} ---")
        print(response)
        
        # Parse the AI's response to see if it wants to use a tool
        action, input = extract_answer(response)
        
        # Check if the AI wants to use a tool
        if action:
            # The AI wants to use a tool - execute it
            print(f"Using tool: {action} with input: {input}")
            result = known_tools[action](input)    
            print(f"Tool result: {result}")
            
            # Pass the tool result back to the AI as the next input
            # This allows the AI to continue processing with the tool's output
            user_input = f"Tool result: {result}"
            iteration += 1
            
        else:
            # The AI doesn't want to use any more tools - we have our final answer
            print("AI provided final answer (no more tools needed)")
            return response
        
    # If we've hit the iteration limit, return the last response
    print("Reached maximum iterations (10) - returning last response")
    return response 


# =============================================================================
# USER INTERFACE
# =============================================================================

def main():
    """
    Main function that provides the user interface for interacting with the AI agent.
    
    This function:
    1. Displays a welcome message
    2. Runs an infinite loop to accept user input
    3. Processes each user question through the AI agent
    4. Handles errors gracefully
    5. Allows users to exit with 'exit', 'quit', or 'q'
    """
    
    # Display welcome message and instructions
    print("Simple AI Agent - Type 'exit' to quit")
    print("-" * 50)

    # Main user interaction loop
    while True:
        # Get input from the user
        user_input = input("\nEnter your question: ")
        
        # Check if the user wants to exit
        if user_input.lower() in ['exit', 'quit', 'q']:
            print("Goodbye!")
            break

        # Try to process the user's question
        try:
            # Send the user's question to our AI agent
            result = get_the_answer(user_input)
            
            # Display the final result
            print(f"\n--- Final Result ---")
            print(result)
        
        # Handle any errors that might occur
        except Exception as e:
            print(f"Error: {e}")
            print("Please try again or check your setup.")


# =============================================================================
# PROGRAM ENTRY POINT
# =============================================================================

if __name__ == "__main__":
    """
    This is the entry point of the program.
    When you run this file directly (not importing it), this code will execute.
    """
    main()
