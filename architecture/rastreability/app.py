import os
import sqlite3
from fastapi import FastAPI, HTTPException, Depends
from pydantic import BaseModel
from typing import List
import logging
import hashlib

app = FastAPI()

# Setup logging
logging.basicConfig(filename='logs.txt', level=logging.INFO)

# Database setup
DB_FILE = 'db.sqlite'
def init_db():
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS users (email TEXT PRIMARY KEY, password TEXT)''')
    c.execute('''CREATE TABLE IF NOT EXISTS documents (name TEXT PRIMARY KEY, checksum TEXT)''')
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

def log_action(user: str, action: str, doc: str):
    logging.info(f"User {user} performed {action} on {doc}")

# Simple auth dependency
def authenticate(email: str, password: str, conn: sqlite3.Connection = Depends(get_db)):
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
    return {"status": "healthy"}

@app.get("/documents", response_model=List[str])
def list_documents(email: str, password: str, _ = Depends(authenticate)):
    files = [f for f in os.listdir('.') if f.endswith('.txt')]
    log_action(email, "list", "all documents")
    return files

@app.post("/documents/{name}")
def create_document(name: str, content: str, email: str, password: str, _ = Depends(authenticate)):
    with open(f"{name}.txt", "w") as f:
        f.write(content)
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    checksum = hashlib.sha256(content.encode()).hexdigest()
    c.execute("INSERT OR REPLACE INTO documents (name, checksum) VALUES (?, ?)", (name, checksum))
    conn.commit()
    log_action(email, "create", name)
    return {"message": "Document created"}

@app.get("/documents/{name}")
def read_document(name: str, email: str, password: str, _ = Depends(authenticate)):
    try:
        with open(f"{name}.txt", "r") as f:
            content = f.read()
        log_action(email, "read", name)
        return {"content": content}
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail="Document not found")

@app.put("/documents/{name}")
def update_document(name: str, content: str, email: str, password: str, _ = Depends(authenticate)):
    try:
        with open(f"{name}.txt", "w") as f:
            f.write(content)
        conn = sqlite3.connect(DB_FILE)
        c = conn.cursor()
        checksum = hashlib.sha256(content.encode()).hexdigest()
        c.execute("UPDATE documents SET checksum=? WHERE name=?", (checksum, name))
        conn.commit()
        log_action(email, "update", name)
        return {"message": "Document updated"}
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail="Document not found")

@app.get("/logs")
def get_logs():
    """Endpoint auxiliar para testes de rastreabilidade"""
    try:
        if os.path.exists('logs.txt'):
            with open('logs.txt', 'r') as f:
                return {"logs": f.read().splitlines()}
        return {"logs": []}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
        log_action(email, "update", name)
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
        log_action(email, "delete", name)
        return {"message": "Document deleted"}
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail="Document not found")

@app.get("/logs")
def view_logs(email: str, password: str, _ = Depends(authenticate)):
    with open('logs.txt', 'r') as f:
        logs = f.read()
    return {"logs": logs}