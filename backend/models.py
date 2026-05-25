from sqlalchemy import Column, Integer, String
from pydantic import BaseModel
from typing import Optional
from database import Base


# 数据库模型
class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    hashed_password = Column(String)


# Pydantic 请求模型
class UserCreate(BaseModel):
    username: str
    password: str


class UserLogin(BaseModel):
    username: str
    password: str


class NameRequest(BaseModel):
    surname: str
    gender: str
    style: str  # 古风/现代/英文
    extra_info: Optional[str] = None


# Pydantic 响应模型
class Token(BaseModel):
    access_token: str
    token_type: str


class NameResponse(BaseModel):
    names: list[str]
