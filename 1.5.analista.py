from agno.models.groq import Groq
from agno.agent import Agent
from agno.tools.yfinance import YFinanceTools
from dotenv import load_dotenv
from agno.db.sqlite import SqliteDb
#from agno.models.openai import OpenAIResponses

load_dotenv()
db = SqliteDb(db_file="tmp/data.db")

agent = Agent(    
    name="Analista Financeiro",
    tools=[YFinanceTools()],
    model = Groq(id="llama-3.3-70b-versatile"), 
    #model=OpenAIResponses(id="gpt-5.4-nano"),
    db=db,
    add_history_to_context=True,  
    num_history_runs=3,
    enable_user_memories=True,
    add_memories_to_context=True,
    instructions="Você é um analista e tem diferentes clientes. Lembre-se de cada cliente, suas informações e preferências.", 
)

#agent.print_response("Olá, prefiro a resposta em formato de tabelas, gosto de poucas informações.",session_id="petrobras_session", user_id="analista_petrobras")
#agent.print_response("Olá, prefiro a resposta em formato de texto, gosto de bastante detalhes",session_id="vale_session", user_id="analista_vale")
agent.print_response("Qual a cotação da Petrobras?",session_id="petrobras_session_2", user_id="analista_petrobras")
agent.print_response("Qual é o valor da vale?",session_id="vale_session_2", user_id="analista_vale")