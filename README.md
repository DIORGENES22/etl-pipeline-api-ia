# ETL Pipeline com API e IA Generativa (Mock)

Este projeto implementa um **pipeline ETL** em Python que:

- Extrai dados de usuários a partir de uma **API REST local**
- Lê IDs de usuários a partir de um arquivo CSV
- Gera mensagens personalizadas sobre investimentos (IA generativa ou mock)
- Atualiza os usuários na API com os dados processados

O projeto foi estruturado de forma modular, simulando um **cenário real de mercado**.

---

## 🧱 Estrutura do Projeto

ETL-PIPELINE
├── data/
│ └── SCD.csv
├── scripts/
│ └── inserirDados.py
├── services/
│ ├── init.py
│ ├── api_service.py
│ └── ai_generator_service.py
├── main.py
└── README.md


---

## 🔄 Fluxo do Pipeline (ETL)

### 1️⃣ Extract (Extração)
- Lê os IDs de usuários a partir do arquivo `data/SCD.csv`
- Busca os dados dos usuários na API REST local (`GET /users/{id}`)

### 2️⃣ Transform (Transformação)
- Gera uma mensagem personalizada sobre investimentos para cada usuário
- A geração pode ser feita por:
  - IA Generativa (OpenAI), qie necessita de token para ser utilizado **ou**
  - Função mock (sem dependência de token)

### 3️⃣ Load (Carga)
- Atualiza os dados do usuário na API local (`PUT /users/{id}`)


### Endpoints utilizados:

- `GET /users/{id}` → Busca usuário
- `PUT /users/{id}` → Atualiza usuário
- `POST /users` → Criação inicial de usuários (script auxiliar)

---

## 🧠 IA Generativa (Mock)

Para evitar dependência de token, foi usado no projeto  **mock**, retornando mensagens fixas.


Tecnologias Utilizadas

Python 3

Pandas

Requests

API REST

Estrutura modular com services

IA Generativa (OpenAI ou Mock) 
