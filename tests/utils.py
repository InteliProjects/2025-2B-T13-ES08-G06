import os
import time
import requests

# --- Configurações ---
# Portas corrigidas conforme docker-compose.yml
# Rastreabilidade: 8001
# Integridade: 8002
# Disponibilidade: 8003
AVAILABILITY_URL = os.getenv("AVAILABILITY_URL", "http://localhost:8003")
INTEGRITY_URL = os.getenv("INTEGRITY_URL", "http://localhost:8002")
TRACEABILITY_URL = os.getenv("TRACEABILITY_URL", "http://localhost:8001")

AUTH_HEADERS = {"Authorization": "Bearer test-token"}

# --- Helpers de UI (Cores e Prints) ---
class Colors:
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    END = '\033[0m'
    BOLD = '\033[1m'

def print_header(text):
    print(f"\n{Colors.BOLD}{Colors.CYAN}{'=' * 70}{Colors.END}")
    print(f"{Colors.BOLD}{Colors.CYAN}{text.center(70)}{Colors.END}")
    print(f"{Colors.BOLD}{Colors.CYAN}{'=' * 70}{Colors.END}\n")

def print_success(text):
    print(f"{Colors.GREEN}✓ {text}{Colors.END}")

def print_error(text):
    print(f"{Colors.RED}✗ {text}{Colors.END}")

def print_info(text):
    print(f"{Colors.BLUE}ℹ {text}{Colors.END}")

def print_warning(text):
    print(f"{Colors.YELLOW}⚠ {text}{Colors.END}")

# --- Helpers de Rede ---
def wait_for_service(service_url, service_name="Service"):
    """Aguardar o serviço estar online"""
    print_info(f"Aguardando {service_name} em {service_url}...")
    max_retries = 5
    for i in range(max_retries):
        try:
            response = requests.get(f"{service_url}/health", timeout=2)
            if response.status_code == 200:
                print_success(f"{service_name} está online!")
                return True
            else:
                print(f"   Serviço respondeu com status {response.status_code}...")
        except requests.exceptions.RequestException:
            time.sleep(1)
            print(f"   Tentativa {i+1}/{max_retries}...")
    
    print_error(f"{service_name} não respondeu corretamente (esperado 200 OK).")
    return False
