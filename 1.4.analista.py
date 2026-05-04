from agno.models.groq import Groq
from agno.agent import Agent
from agno.tools.yfinance import YFinanceTools
from dotenv import load_dotenv
from agno.db.sqlite import SqliteDb

load_dotenv()
db = SqliteDb(db_file="tmp/data.db")

agent = Agent(    
    name="Analista Financeiro",
    tools=[YFinanceTools()],
    model = Groq(id="llama-3.3-70b-versatile"), 
    db=db,
    add_history_to_context=True,  
    num_history_runs=3,
    instructions="Use tabelas para mostrar a informação final. Não inclua nenhum outro texto.", 
)

agent.print_response("Qual a cotação da Petrobras?",session_id="petrobras_session", user_id="analista_petrobras")
agent.print_response("Qual é o valor da vale?",session_id="vale_session", user_id="analista_vale")
agent.print_response("Quais empresas já consultamos a cotação?",session_id="petrobras_session", user_id="analista_petrobras")