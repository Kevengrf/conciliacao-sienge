import requests
import json
import base64

SUBDOMAIN = "casahabita"
USER = "casahabita-conciliacao-bancaria"
PASS = "A2dB5I9A6kmfYydcep64n6sr1RP0G3dq"

def test_connection():
    # Generate Basic Auth Token
    credentials = f"{USER}:{PASS}"
    token = base64.b64encode(credentials.encode()).decode()
    print(f"Generated Token: {token}")

    url = f"https://api.sienge.com.br/{SUBDOMAIN}/public/api/v1/checking-accounts"
    
    headers = {
        "Authorization": f"Basic {token}"
    }
    
    print(f"Testing connectivity to: {url}")
    try:
        response = requests.get(url, headers=headers)
        print(f"Status Code: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            results = data.get('results', [])
            if results:
                print(f"SUCCESS: Found {len(results)} accounts.")
                for acc in results:
                    print(f"--- ACCOUNT ---")
                    print(f"NAME: {acc.get('accountName')}")
                    print(f"BANK: {acc.get('bankName')}")
                    print(f"ACCOUNT NUMBER (Visual): {acc.get('accountNumber')}")
                    print(f"COMPANY ID: {acc.get('companyId')}")
                    # Checking if there is a specific ID for the account distinct from number
                    # The YAML said 'accountNumber' is the identifier for 'get statements' usually?
                    # Let's check the API definition again or just dump the object.
                    print(json.dumps(acc, indent=2))
            else:
                print("Connection OK but no accounts found.")
        else:
            print("Failed.")
            print(response.text)
            
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    test_connection()
