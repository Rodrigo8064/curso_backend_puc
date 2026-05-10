import grpc
from concurrent import futures
import user_pb2
import user_pb2_grpc

DB = {
    1: {"name": "Alice", "email": "alice@example.com"},
    2: {"name": "Bob",   "email": "bob@example.com"},
}
next_id = 3


class UserServicer(user_pb2_grpc.UserServiceServicer):

    def GetUser(self, request, context):
        user = DB.get(request.id)
        if not user:
            context.set_code(grpc.StatusCode.NOT_FOUND)
            context.set_details(f"Usuário {request.id} não encontrado")
            return user_pb2.UserResponse()

        return user_pb2.UserResponse(
            id=request.id,
            name=user["name"],
            email=user["email"],
        )

    def CreateUser(self, request, context):
        global next_id
        DB[next_id] = {"name": request.name, "email": request.email}
        response = user_pb2.UserResponse(
            id=next_id,
            name=request.name,
            email=request.email,
        )
        next_id += 1
        return response


def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    user_pb2_grpc.add_UserServiceServicer_to_server(UserServicer(), server)
    server.add_insecure_port("[::]:50051")
    server.start()
    print("Servidor rodando em localhost:50051")
    server.wait_for_termination()


if __name__ == "__main__":
    serve()
