import mysql.connector
from fastapi import FastAPI

app = FastAPI()

@app.get("/api/database")
def db_connection():
    try:
        database = mysql.connector.connect(
            host="localhost",
            user="user",
            password="password",
            database="your_database_name"  # Adicione o nome do seu database
        )
    except mysql.connector.Error as e:
        print(f"Connection failed: {e}")
        return None
    
    return database

def create_table():
    connection = db_connection()
    if connection is None:
        return
    
    cursorObject = connection.cursor()
    
    # Corrigida a sintaxe SQL
    documentRecord = """ CREATE TABLE IF NOT EXISTS DOCUMENT (
        ID INT AUTO_INCREMENT PRIMARY KEY,
        NAME VARCHAR(20) NOT NULL,
        CONTENT TEXT NOT NULL 
        )"""
        
    cursorObject.execute(documentRecord)
    connection.commit()
    connection.close()
    print("Tabela criada com sucesso!")

def show_tables():
    connection = db_connection()
    if connection is None:
        return
    
    cursor = connection.cursor()
    cursor.execute("SHOW TABLES")
    tables = cursor.fetchall()
    
    print("Tabelas no banco de dados:")
    for table in tables:
        print(f"- {table[0]}")
    
    connection.close()

def main():
    create_table()
    show_tables()
    
if __name__ == "__main__":
    main()
    

def insert_new():
    
    dataBase = db_connection()
    cursorObject = dataBase.cursor()
    
    sql = """ 
        LOAD DATA INFILE '/Users/User/2025-2B-T13-ES08-G06/rnfs/escalabilidade/txt/projeto1.txt'
        INTO TABLE DOCUMENT 
        
        """
    cursorObject.executemany(sql, val)
    


app.post("/api/logs")
def generate_log():
    
    class Tracebility:
        
        def __init__(self, user, permission, data_modification, date):
            self.user = user
            self.permission = permission
            self.data_modification = data_modification
            self.date = date
            
    lok = Tracebility()
    set = setattr(lok, "henrique", "admin", "planejamento", "2025-12-20")
    
    
        
        
        
    


# what i need to save in the database ? i can save a document que tem um name, content que seria um texto,

# ver os documentos que podem ser mechidos (poder acessar, alterar ou deletar) -> criar aplicação de terminal com opções. 

# quando ele entrar em um dos documentos -> pedir para ele colocar email e senha. 

# mostrar pra ele as opções que ele tem para aquele documento (altera, visualizar, deletar)

# camadas de acesso para integridade de acessos -> um worker nao pode acessar a função deletar

# assim que ele acessa, ele pode fazer modificações, 