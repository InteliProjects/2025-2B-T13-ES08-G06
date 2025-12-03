import sys
import os
import requests
import uuid
import time

# Adiciona o diretório pai ao path para importar utils
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from utils import TRACEABILITY_URL, print_header, print_success, print_error, print_info, print_warning, wait_for_service

# RNF: Rastreabilidade / Accountability
# Elemento Arquitetural: architecture/rastreability/app.py (Logging estruturado)
# Objetivo: Garantir criação e auditoria de logs para ações de usuários.

def test_audit_logs_creation():
    """
    RNF: Rastreabilidade
    Critério: 100% das ações auditadas e correlacionáveis.
    Entrada: Operação de criação de documento.
    Saída Esperada: Log contendo usuário, ação e recurso.
    """
    print_header("Teste de Rastreabilidade e Logs")
    
    if not wait_for_service(TRACEABILITY_URL, "Traceability Service"):
        return

    # 1. Setup: Criar dados únicos para rastrear
    doc_name = f"test_doc_{uuid.uuid4()}"
    content = "Conteúdo confidencial"
    user_email = "auditor@example.com"
    password = "securepass"
    
    print_info(f"Registrando usuário {user_email}...")
    try:
        requests.post(f"{TRACEABILITY_URL}/register", json={"email": user_email, "password": password})
    except:
        pass # Pode já existir
    
    # 2. Ação: Criar documento
    print_info(f"Criando documento {doc_name}...")
    try:
        response = requests.post(
            f"{TRACEABILITY_URL}/documents/{doc_name}",
            params={"content": content, "email": user_email, "password": password}
        )
        
        if response.status_code == 200:
            print_success("Documento criado com sucesso.")
        else:
            print_error(f"Falha ao criar documento: {response.status_code}")
            return
    except Exception as e:
        print_error(f"Erro de conexão: {e}")
        return
    
    # 3. Verificação: Checar se o log foi gerado
    print_info("Verificando existência de logs de auditoria via API...")
    
    log_found = False
    try:
        # Tenta obter logs via endpoint (melhor prática para testes)
        log_response = requests.get(f"{TRACEABILITY_URL}/logs")
        if log_response.status_code == 200:
            logs = log_response.json().get("logs", [])
            expected_log_part = f"User {user_email} performed create on {doc_name}"
            
            # Verifica se alguma linha contém o log esperado
            for line in logs:
                if expected_log_part in line:
                    log_found = True
                    break
        else:
            print_warning(f"Endpoint /logs retornou {log_response.status_code}. Tentando arquivo físico...")
            raise Exception("Endpoint indisponível")

    except Exception as e:
        # Fallback para arquivo físico (mantido para compatibilidade)
        try:
            possible_paths = ["logs.txt", "architecture/rastreability/logs.txt"]
            for path in possible_paths:
                if os.path.exists(path):
                    with open(path, "r") as f:
                        logs = f.read()
                        expected_log_part = f"User {user_email} performed create on {doc_name}"
                        if expected_log_part in logs:
                            log_found = True
                            break
        except Exception as ex:
            print_error(f"Erro ao ler logs: {ex}")

    if log_found:
        print_success("Log de auditoria encontrado e validado.")
    else:
        print_warning("Log de auditoria não encontrado.")

if __name__ == "__main__":
    test_audit_logs_creation()
