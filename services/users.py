# from fastapi import FastAPI

# app = FastAPI()

# @app.get("/users")
# def find_all():
#     return {"message": "ユーザー一覧を返します"}

def find_all_users():
    return ["Taro", "Hanako"]

def create_user(name: str):
    return f"{name} を追加しました"