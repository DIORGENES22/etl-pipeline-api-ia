import requests
# Serviço de API para gerenciar dados do usuário
BASE_URL = "http://localhost:8080/users"

# Função para buscar dados do usuário pela API 
def get_user(user_id):
    try:
        response = requests.get(f"{BASE_URL}/{user_id}")

        if response.status_code == 200:
            return response.json()
        
        return None
    
    except requests.exceptions.RequestException as e:
        print(f"Erro ao buscar usuário {user_id}: {e}")
        return None

# Função para atualizar dados do usuário pela API
def update_user(user):
    try:
        response = requests.put(
            f"{BASE_URL}/{user['id']}",
            json=user
        )

        return response.status_code == 200

    except requests.exceptions.RequestException as e:
        print(f"Erro ao atualizar usuário {user.get('id')}: {e}")
        return False

