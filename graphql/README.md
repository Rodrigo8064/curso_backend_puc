pip install strawberry-graphql uvicorn

###para Executar
# Terminal 1
python main.py

# Terminal 2
python client.py

### Saída esperada
{'users': [{'id': 1, 'name': 'Alice', 'email': 'alice@example.com'}, {'id': 2, ...}]}
{'user': {'name': 'Alice'}}          # só o campo pedido, sem email
{'user': None}                       # usuário 99 não existe
{'createUser': {'id': 3, 'name': 'Carol'}}
{'deleteUser': True}
