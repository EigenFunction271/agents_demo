from openai import OpenAI
from dotenv import load_dotenv
import os
from tools import get_stock_price, calculator


# Define the agent as an object - we want this object to query the LLM and receive a response.

class Agent
	def __init__(self):
		load_dotenv() #IMPORTANT: NEVER PUSH YOUR ENV KEYS TO PRODUCTION
		self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
		self.system_msg = []
		self.messages.append({"role": "system", "content": self.system_msg})

	def send_message(self, message):
		self.messages.append({"role": "user", "content": str(message)})
		response = self.client.chat.completions.create(
			models="gpt-4o",
			messages=self.messages
		)
	
		return response.choices[0].message.content



