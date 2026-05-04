#from agno.models.groq import Groq
from agno.models.openai import OpenAIChat
from agno.agent import Agent
from agno.tools.tavily import TavilyTools
from dotenv import load_dotenv
load_dotenv()

def celsius_to_fh(temperatura_celsius: float):
    """
    Converte temperatura de Celsius para Fahrenheit.

    Args:
        temperatura_celsius (float): Temperatura em graus Celsius

    Returns:
        float: Temperatura convertida pra Fahrenheit
    """
    return(temperatura_celsius * 9/5) + 32

agent = Agent(    
    tools=[
        TavilyTools(),
        celsius_to_fh,
        ],  
    #model = Groq(id="llama-3.3-70b-versatile"), 
    model = OpenAIChat(id="gpt-5.4-nano"),
    debug_mode=True 
)

agent.print_response("Use suas ferramentas para pesquisar a temperatura de hoje em Denver, nos Estados Unidos, em Fahrenheit.")