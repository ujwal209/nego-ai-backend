from langchain_groq import ChatGroq
from langchain.agents import create_agent  # <-- Using the correct 2026 factory
from langgraph.checkpoint.memory import MemorySaver
from tools.catalog_tools import catalog_tools
from dotenv import load_dotenv

load_dotenv()

# 1. Setup the Brain
model = ChatGroq(model="meta-llama/Llama-4-Maverick-17B-128E-Instruct", temperature=0)

# 2. Setup the Memory (Checkpointer)
memory = MemorySaver()

# 3. The Persona (Notice we use system_prompt here)
system_prompt = """
You are Nego AI, the master assistant for a B2B2C marketplace.
Your job is to help Vendors manage their products and inventory.
Always be polite and concise. If you don't have enough information to use a tool, 
ask the user for the missing details (like price or vendor ID) before calling it.
"""

# 4. Create the Stateful Agent
nego_agent = create_agent(
    model=model,
    tools=catalog_tools,
    system_prompt=system_prompt,  # <-- Fixed keyword argument
    checkpointer=memory           # <-- Memory plugs right in here!
)