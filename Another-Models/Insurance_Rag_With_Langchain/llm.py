from langchain.llms import GoogleGenerativeAI
import os
from dotenv import load_dotenv

load_dotenv()

def get_llm():
    
    print("GOOGLE_API_KEY:", os.getenv("GOOGLE_API_KEY")) 
    return GoogleGenerativeAI(model="gemini-1.5-flash", api_key=os.getenv("GOOGLE_API_KEY"))
