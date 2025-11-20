import os
import sqlite3
from fastapi import FastAPI, HTTPException, Depends
from pydantic import BaseModel
from typing import List
import random  # For simulating failures

app = FastAPI()

# Database setup
DB_FILE = 'db.sqlite'
def init_db():
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS users (email TEXT PRIMARY KEY, password TEXT)''')
    c.execute('''CREATE TABLE IF NOT EXISTS documents (name TEXT PRIMARY KEY)''')
    conn.commit()
    conn.close()

init_db()

class User(BaseModel):
    email: str
    password: str

class Document(BaseModel):
    name: str
    content: str

def get_db():
    conn = sqlite3.connect(DB_FILE)
    try:
        yield conn
    finally:
        conn.close()

# Simple auth dependency
def authenticate(email: str, password: str, conn: sqlite3.Connection = Depends(get_db)):
    if random.random() < 0.1:  # Simulate 10% failure rate for availability test
        raise HTTPException(status_code=503, detail="Service temporarily unavailable")
    c = conn.cursor()
    c.execute("SELECT * FROM users WHERE email=? AND password=?", (email, password))
    user = c.fetchone()
    if not user:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    return email

@app.post("/register")
def register(user: User, conn: sqlite3.Connection = Depends(get_db)):
    c = conn.cursor()
    try:
        c.execute("INSERT INTO users (email, password) VALUES (?, ?)", (user.email, user.password))
        conn.commit()
        return {"message": "User registered"}
    except sqlite3.IntegrityError:
        raise HTTPException(status_code=400, detail="User already exists")

@app.get("/health")
def health_check():
    if random.random() < 0.1:
        raise HTTPException(status_code=503, detail="Unhealthy")
    return {"status": "healthy"}

@app.get("/documents", response_model=List[str])
def list_documents(email: str, password: str, _ = Depends(authenticate)):
    files = [f for f in os.listdir('.') if f.endswith('.txt')]
    return files

@app.post("/documents/{name}")
def create_document(name: str, content: str, email: str, password: str, _ = Depends(authenticate)):
    with open(f"{name}.txt", "w") as f:
        f.write(content)
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute("INSERT OR REPLACE INTO documents (name) VALUES (?)", (name,))
    conn.commit()
    return {"message": "Document created"}

@app.get("/documents/{name}")
def read_document(name: str, email: str, password: str, _ = Depends(authenticate)):
    try:
        with open(f"{name}.txt", "r") as f:
            content = f.read()
        return {"content": content}
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail="Document not found")

@app.put("/documents/{name}")
def update_document(name: str, content: str, email: str, password: str, _ = Depends(authenticate)):
    try:
        with open(f"{name}.txt", "w") as f:
            f.write(content)
        return {"message": "Document updated"}
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail="Document not found")

@app.delete("/documents/{name}")
def delete_document(name: str, email: str, password: str, _ = Depends(authenticate)):
    try:
        os.remove(f"{name}.txt")
        conn = sqlite3.connect(DB_FILE)
        c = conn.cursor()
        c.execute("DELETE FROM documents WHERE name=?", (name,))
        conn.commit()
        return {"message": "Document deleted"}
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail="Document not found")