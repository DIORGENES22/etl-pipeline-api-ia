from services.api_service import get_user, update_user
from services.ai_generator_service import generate_ai_news

import pandas as pd
import json


# Carregar IDs do CSV
df = pd.read_csv("data/SCD.csv")
user_ids = df["UserID"].tolist()


# Buscar dados dos usuários na API local com os IDs fornecidos no CSV
# usando list comprehension
users = [
    user
    for user_id in user_ids
    if (user := get_user(user_id)) is not None
]


# Exibir dados dos usuários buscados em JSON formatado
# indent=2 → identação
# ensure_ascii=False → permite caracteres especiais
print(json.dumps(users, indent=2, ensure_ascii=False))


# Gerar mensagens personalizadas e fazer append em uma lista de dicionários
messages = []

for user in users:
    news = generate_ai_news(user)
    print(f"Mensagem para {user['name']}: {news}")

    messages.append({
        "UserID": user["id"],
        "Name": user["name"],
        "Mensagem": news
    })


# Atualizar usuários com as mensagens geradas
for user in users:
    success = update_user(user)
    print(f"User {user['name']} updated? {success}!")



