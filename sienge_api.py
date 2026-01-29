import os
import requests
from dotenv import load_dotenv

load_dotenv()

SIENGE_SUBDOMAIN = os.getenv("SIENGE_SUBDOMAIN")
API_TOKEN = os.getenv("SIENGE_API_TOKEN")
BASE_URL = f"https://api.sienge.com.br/{SIENGE_SUBDOMAIN}/public/api/v1"

def get_statements(start_date, end_date, account_number, company_id=None):
    """
    Fetch account statements from Sienge API.
    """
    url = f"{BASE_URL}/accounts-statements"
    
    headers = {
        "Authorization": f"Basic {API_TOKEN}",
        "Content-Type": "application/json"
    }
    
    params = {
        "startDate": start_date,
        "endDate": end_date,
        "accountNumber": account_number,
        "limit": 300
    }

    if company_id:
        params["companyId"] = company_id

    import time
    max_retries = 3
    retry_delay = 5

    for attempt in range(max_retries):
        try:
            response = requests.get(url, headers=headers, params=params)
            
            if response.status_code == 429:
                print(f"  [API] Limite de requisições excedido. Aguardando {retry_delay}s... (Tentativa {attempt+1}/{max_retries})")
                time.sleep(retry_delay)
                retry_delay *= 2 # Exponential backoff
                continue
                
            response.raise_for_status()
            return response.json().get('results', [])
            
        except requests.exceptions.RequestException as e:
            print(f"Error fetching statements: {e}")
            if 'response' in locals() and response.content:
                print(f"Response: {response.content.decode()}")
            return []
    
    print("  [API] Falha após várias tentativas.")
    return []

def list_checking_accounts():
    """
    Fetch all checking accounts from Sienge.
    """
    url = f"{BASE_URL}/checking-accounts"
    headers = {
        "Authorization": f"Basic {API_TOKEN}",
        "Content-Type": "application/json"
    }
    params = {"limit": 200}
    
    try:
        response = requests.get(url, headers=headers, params=params)
        response.raise_for_status()
        return response.json().get('results', [])
    except Exception as e:
        print(f"Error fetching accounts: {e}")
        return []

if __name__ == "__main__":
    # Test execution
    # accounts = list_checking_accounts()
    # print(f"Found {len(accounts)} accounts")
    pass
