import os
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

# Load environment variables
load_dotenv()

# Initialize LLM
def get_llm():
    """Initialize and return the Groq LLM"""
    os.environ["GROQ_API_KEY"] = os.getenv("GROQ_API_KEY")
    return init_chat_model("groq:llama-3.3-70b-versatile")

llm = get_llm()