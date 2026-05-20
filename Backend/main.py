from fastapi import FastAPI
from database import engine,Base
from models import User
from database import SessionLocal
from schemas import RegisterRequest
from schemas import LoginRequest
from auth import (
    hash_password,
    verify_password,
    create_access_token
)
app = FastAPI()
Base.metadata.create_all(bind=engine)


@app.get("/")
def home():
    return {"message": "Backend running"}


@app.post("/register")
def register(user: RegisterRequest):

    db = SessionLocal()

    existing_user = db.query(User).filter(
        User.email == user.email
    ).first()

    if existing_user:
        return {
            "message": "Email already registered"
        }

    hashed_password = hash_password(user.password)

    new_user = User(
        full_name=user.full_name,
        username=user.username,
        email=user.email,
        phone=user.phone,
        hashed_password=hashed_password
    )

    db.add(new_user)

    db.commit()

    db.refresh(new_user)

    return {
        "message": "User registered successfully"
    }
@app.post("/login")
def login(user: LoginRequest):

    db = SessionLocal()

    db_user = db.query(User).filter(
        User.email == user.email
    ).first()

    if not db_user:
        return {
            "message": "Invalid email"
        }

    password_correct = verify_password(
        user.password,
        db_user.hashed_password
    )

    if not password_correct:
        return {
            "message": "Invalid password"
        }

    access_token = create_access_token({
        "sub": db_user.email
    })

    return {
        "message": "Login successful",
        "access_token": access_token
    }