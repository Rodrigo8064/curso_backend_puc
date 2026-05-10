import grpc
import user_pb2
import user_pb2_grpc

def main():
    with grpc.insecure_channel("localhost:50051") as channel:
        stub = user_pb2_grpc.UserServiceStub(channel)

        # Buscar usuário existente
        resp = stub.GetUser(user_pb2.GetUserRequest(id=1))
        print(f"Encontrado → {resp.name} | {resp.email}")

        # Tentar buscar usuário inexistente
        try:
            stub.GetUser(user_pb2.GetUserRequest(id=99))
        except grpc.RpcError as e:
            print(f"Erro: {e.code()} — {e.details()}")

        # Criar novo usuário
        novo = stub.CreateUser(user_pb2.CreateUserRequest(
            name="Carol",
            email="carol@example.com",
        ))
        print(f"Criado → id={novo.id} | {novo.name}")

if __name__ == "__main__":
    main()
