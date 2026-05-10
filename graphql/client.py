import requests

URL = "http://localhost:8000"

def run(query: str, variables: dict = {}):
    resp = requests.post(URL, json={"query": query, "variables": variables})
    data = resp.json()
    if "errors" in data:
        print(f"Erro: {data['errors']}")
    else:
        print(data["data"])


# Buscar todos os usuários
run("""
    query {
        users {
            id
            name
            email
        }
    }
""")

# Buscar somente o nome de um usuário (sem o email)
run("""
    query {
        user(id: 1) {
            name
        }
    }
""")

# Buscar usuário inexistente
run("""
    query {
        user(id: 99) {
            name
        }
    }
""")

# Criar usuário
run("""
    mutation {
        createUser(input: { name: "Carol", email: "carol@example.com" }) {
            id
            name
        }
    }
""")

# Deletar usuário
run("""
    mutation {
        deleteUser(id: 2)
    }
""")
