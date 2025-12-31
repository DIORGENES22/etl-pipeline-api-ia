# função mock de IA generativa
def generate_ai_news(user):
    return (
        f"{user['name']}, investir regularmente ajuda a alcançar "
        "estabilidade financeira no futuro."
    )







#==============================================================
#==============================================================
#===============================================================





# função real de IA generativa
"""
from openai import OpenAI

api_key = "sua_chave_de_api_aqui"

def generate_ai_news(user):
    response = client.responses.create(
        model="gpt-4.1-mini",
        input=(
            f"Crie uma mensagem curta (máx. 100 caracteres) "
            f"sobre investimentos para o cliente {user['name']}."
        )
    )
    return response.output_text.strip()
"""
