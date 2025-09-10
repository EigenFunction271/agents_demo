from openai import OpenAI
from dotenv import load_dotenv
import os
from tools import get_stock_price, calculator


# Define the agent as an object - we want this object to query the LLM and receive a response.

class Agent:
    def __init__(self):

	# This sets up the LLM connection to check how we want the model to behave and what we want it to do. 	

        load_dotenv()
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        self.system_msg = open("prompt.txt", "r").read()
        self.messages = []
        self.messages.append({"role": "system", "content": self.system_msg})

	
	# This controls how the user's message gets sent to the LLM.
    def send_message(self, message):
        self.messages.append({"role": "user", "content": message})
        response = self.client.chat.completions.create(
            model="gpt-4o",
            messages=self.messages
        )
        self.messages.append({"role": "assistant", "content": response.choices[0].message.content})

        return response.choices[0].message.content




known_tools = {
    "calculate": calculator,
    "get_stock_price": get_stock_price
}




# We need to parse the LLM response to translate it to tool calls

def extract_answer(response):
    action_regex = r"Action: (.*?)\n"
    input_regex = r"Action Input: (.*?)\n"

    lines = response.split("\n")
    action = None
    input = None


    for line in lines:
        if "Action: " in line:
            action = line.split("Action: ")[1]
        if "Action Input: " in line:
            input = line.split("Action Input: ")[1]
    return action, input    




def get_the_answer(user_input):
    agent = Agent()
    iteration = 0
    while True and iteration < 10:
        print(f"\n--- Iteration {iteration} ---")
        task = user_input
        response = agent.send_message(task)
        print(f"\n--- Response {iteration} ---")
        print(response)
        action, input = extract_answer(response)
        if action:
            result = known_tools[action](input)    
            print(f"Result: {result}")
            user_input = result
            iteration += 1
        else:
            return extract_answer(response)
        
    return 


def main():
        print("Simple AI Agent - Type 'exit' to quit")
        print("-" * 50)

        while True:
        user_input = input("\nEnter your question: ")
        
        if user_input.lower() in ['exit', 'quit', 'q']:
            print("Goodbye!")
            break

        try:
            result = get_the_answer(user_input)
            print(f"\n--- Result ---")
            print(result)
        
        except Exception as e:
            print(f"Error: {e}")



if __name__ == "__main__":
    main()
