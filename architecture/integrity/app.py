import os
import sqlite3
from fastapi import FastAPI, HTTPException, Depends
from pydantic import BaseModel
from typing import List
import hashlib

app = FastAPI()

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
    return files

@app.post("/documents/{name}")
def create_document(name: str, content: str, email: str, password: str, _ = Depends(authenticate)):
    checksum = hashlib.sha256(content.encode()).hexdigest()
    with open(f"{name}.txt", "w") as f:
        f.write(content)
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute("INSERT OR REPLACE INTO documents (name, checksum) VALUES (?, ?)", (name, checksum))
    conn.commit()
    return {"message": "Document created with integrity checksum"}

@app.get("/documents/{name}")
def read_document(name: str, email: str, password: str, _ = Depends(authenticate)):
    try:
        with open(f"{name}.txt", "r") as f:
            content = f.read()
        conn = sqlite3.connect(DB_FILE)
        c = conn.cursor()
        c.execute("SELECT checksum FROM documents WHERE name=?", (name,))
        stored_checksum = c.fetchone()
        if not stored_checksum:
            raise HTTPException(status_code=404, detail="Document not found")
        calc_checksum = hashlib.sha256(content.encode()).hexdigest()
        if calc_checksum != stored_checksum[0]:
            raise HTTPException(status_code=400, detail="Integrity check failed - data corrupted")
        return {"content": content}
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail="Document not found")

@app.put("/documents/{name}")
def update_document(name: str, content: str, email: str, password: str, _ = Depends(authenticate)):
    try:
        with open(f"{name}.txt", "r") as f:
            old_content = f.read()
        old_checksum = hashlib.sha256(old_content.encode()).hexdigest()
        conn = sqlite3.connect(DB_FILE)
        c = conn.cursor()
        c.execute("SELECT checksum FROM documents WHERE name=?", (name,))
        stored_checksum = c.fetchone()[0]
        if old_checksum != stored_checksum:
            raise HTTPException(status_code=400, detail="Integrity check failed before update")
        new_checksum = hashlib.sha256(content.encode()).hexdigest()
        with open(f"{name}.txt", "w") as f:
            f.write(content)
        c.execute("UPDATE documents SET checksum=? WHERE name=?", (new_checksum, name))
        conn.commit()
        return {"message": "Document updated with integrity check"}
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