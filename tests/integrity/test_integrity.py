import sys
import os
import requests
import uuid
import hashlib

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from utils import INTEGRITY_URL, print_header, print_success, print_error, print_info, print_warning, wait_for_service

def test_checksum_validation():
    print_header("Teste de Integridade de Dados (Checksum)")
    
    if not wait_for_service(INTEGRITY_URL, "Integrity Service"):
        return

    doc_name = f"integrity_doc_{uuid.uuid4()}"
    content = "Dados sensíveis e íntegros"
    user_email = "integrity@example.com"
    password = "securepass"
    
    print_info(f"Registrando usuário {user_email}...")
    try:
        requests.post(f"{INTEGRITY_URL}/register", json={"email": user_email, "password": password})
    except:
        pass

    print_info(f"Criando documento {doc_name}...")
    response = requests.post(
        f"{INTEGRITY_URL}/documents/{doc_name}",
        params={"content": content, "email": user_email, "password": password}
    )
    
    if response.status_code != 200:
        print_error(f"Falha ao criar documento: {response.status_code}")
        return

    print_info("Simulando corrupção de dados no arquivo físico...")
    file_path = f"{doc_name}.txt"
    
    try:
        target_path = None
        possible_paths = [file_path, f"architecture/integrity/{file_path}"]
        
        for p in possible_paths:
            if os.path.exists(p):
                target_path = p
                break
        
        if target_path:
            with open(target_path, "w") as f:
                f.write("DADOS CORROMPIDOS")
            
            print_info("Tentando ler documento corrompido...")
            read_response = requests.get(
                f"{INTEGRITY_URL}/documents/{doc_name}",
                params={"email": user_email, "password": password}
            )
            
            if read_response.status_code == 400 and "Integrity check failed" in read_response.json().get("detail", ""):
                print_success("Divergência de integridade detectada com sucesso (HTTP 400).")
            else:
                print_error(f"Falha na detecção de integridade. Status: {read_response.status_code}")
            
            try:
                os.remove(target_path)
            except:
                pass
        else:
            print_warning("Não foi possível acessar o arquivo para simular corrupção (ambiente isolado?). Teste pulado.")
            
    except Exception as e:
        print_error(f"Erro na execução do teste de integridade: {e}")

if __name__ == "__main__":
    test_checksum_validation()
