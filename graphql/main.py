import strawberry
from strawberry.asgi import GraphQL
import uvicorn
from typing import Optional

# ----------------------------
# "Banco de dados" em memória
# ----------------------------
DB: dict[int, dict] = {
    1: {"id": 1, "name": "Alice", "email": "alice@example.com"},
    2: {"id": 2, "name": "Bob",   "email": "bob@example.com"},
}
next_id = 3


# ----------------------------
# Types  (equivalente ao .proto ou ao schema Pydantic)
# ----------------------------
@strawberry.type
class User:
    id:    int
    name:  str
    email: str


@strawberry.input
class CreateUserInput:
    name:  str
    email: str


# ----------------------------
# Query  (equivalente ao GET)
# ----------------------------
@strawberry.type
class Query:

    @strawberry.field
    def user(self, id: int) -> Optional[User]:
        data = DB.get(id)
        if not data:
            return None
        return User(**data)

    @strawberry.field
    def users(self) -> list[User]:
        return [User(**u) for u in DB.values()]


# ----------------------------
# Mutation  (equivalente ao POST/PUT/DELETE)
# ----------------------------
@strawberry.type
class Mutation:

    @strawberry.mutation
    def create_user(self, input: CreateUserInput) -> User:
        global next_id
        new_user = {"id": next_id, "name": input.name, "email": input.email}
        DB[next_id] = new_user
        next_id += 1
        return User(**new_user)

    @strawberry.mutation
    def delete_user(self, id: int) -> bool:
        if id not in DB:
            return False
        del DB[id]
        return True


# ----------------------------
# App
# ----------------------------
schema = strawberry.Schema(query=Query, mutation=Mutation)
app = GraphQL(schema)

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
