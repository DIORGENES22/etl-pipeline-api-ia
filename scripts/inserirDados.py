"""import requests

url = "http://localhost:8080/users"

users = [
    {
        "name": "Pierre",
        "account": {
            "number": "15121-5",
            "agency": "0008",
            "balance": 1000.0,
            "limit": 500.0
        },
        "card": {
            "number": "1234 5678 0000 0001",
            "limit": 1000.0
        }
    },
    {
        "name": "Ana",
        "account": {
            "number": "98452-1",
            "agency": "0010",
            "balance": 2500.0,
            "limit": 1500.0
        },
        "card": {
            "number": "1234 5678 0000 0002",
            "limit": 2000.0
        }
    },
    {
        "name": "Carlos",
        "account": {
            "number": "77441-9",
            "agency": "0003",
            "balance": 300.0,
            "limit": 300.0
        },
        "card": {
            "number": "1234 5678 0000 0003",
            "limit": 500.0
        }
    },
    {
        "name": "Mariana",
        "account": {
            "number": "66532-7",
            "agency": "0008",
            "balance": 5000.0,
            "limit": 3000.0
        },
        "card": {
            "number": "1234 5678 0000 0004",
            "limit": 4000.0
        }
    },
    {
        "name": "João",
        "account": {
            "number": "11223-4",
            "agency": "0001",
            "balance": 150.0,
            "limit": 150.0
        },
        "card": {
            "number": "1234 5678 0000 0005",
            "limit": 300.0
        }
    }
]


for user in users:
    response = requests.post(url, json=user)

    if response.status_code in (200, 201):
        print(f"✅ Usuário {user['name']} criado com sucesso")
    else:
        print(f"❌ Erro ao criar {user['name']}: {response.status_code}")
        print(response.text)"""