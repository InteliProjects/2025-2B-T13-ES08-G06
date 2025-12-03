import pytest
import os
import requests
import time

# Configuração dos endpoints dos serviços
# Em um ambiente real, estes viriam de variáveis de ambiente
@pytest.fixture(scope="session")
def availability_service_url():
    return os.getenv("AVAILABILITY_URL", "http://localhost:8001")

@pytest.fixture(scope="session")
def integrity_service_url():
    return os.getenv("INTEGRITY_URL", "http://localhost:8002")

@pytest.fixture(scope="session")
def traceability_service_url():
    return os.getenv("TRACEABILITY_URL", "http://localhost:8003")

@pytest.fixture(scope="session")
def auth_headers():
    # Simulação de headers de autenticação
    return {"Authorization": "Bearer test-token"}

@pytest.fixture
def wait_for_service(availability_service_url):
    """Helper para aguardar o serviço estar online"""
    max_retries = 5
    for _ in range(max_retries):
        try:
            requests.get(f"{availability_service_url}/health")
            return True
        except requests.exceptions.ConnectionError:
            time.sleep(1)
    return False
