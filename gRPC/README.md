pip install grpcio grpcio-tools

#Isso gera user_pb2.py user_pb2_grpc.py. Você não edita esses arquivos.
python -m grpc_tools.protoc -I. --python_out=. --grpc_python_out=. user.proto

# Terminal 1
python server.py

# Terminal 2
python client.py

Encontrado → Alice | alice@example.com
Erro: StatusCode.NOT_FOUND — Usuário 99 não encontrado
Criado → id=3 | Carol
