from agno.models.groq import Groq
from agno.agent import Agent
from agno.tools.yfinance import YFinanceTools
from dotenv import load_dotenv
load_dotenv()

agent = Agent(    
    tools=[YFinanceTools()],
    model = Groq(id="llama-3.3-70b-versatile"),   
    debug_mode=True 
)

agent.print_response("Qual a cotação da Apple atual?")