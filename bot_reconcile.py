import os
import time
from playwright.sync_api import sync_playwright
from dotenv import load_dotenv

load_dotenv()

def run_reconciliation(matched_ids, account_id, conciliation_date):
    """
    Automates the manual reconciliation process in Sienge.
    """
    SUBDOMAIN = os.getenv("SIENGE_SUBDOMAIN")
    USER = os.getenv("SIENGE_USER")
    PASSWORD = os.getenv("SIENGE_PASSWORD")
    HEADLESS = os.getenv("HEADLESS", "True").lower() == "true"
    
    LOGIN_URL = f"https://sienge.com.br/{SUBDOMAIN}/login"
    # Note: The actual path might differ slightly based on Sienge version, 
    # but usually it's under Financeiro > ... as per research.
    # We might need to navigate via menu if direct URL is dynamic.
    CONCILIATION_URL = f"https://sienge.com.br/{SUBDOMAIN}/financeiro/caixa-e-bancos/conciliacao/manual"

    print(f"Starting Bot... Reconciling {len(matched_ids)} items.")
    
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=HEADLESS)
        context = browser.new_context()
        page = context.new_page()
        
        # 1. Login
        print("Navigating to Login...")
        page.goto(LOGIN_URL)
        page.fill("input[name='j_username']", USER) # Selector might need adjustment
        page.fill("input[name='j_password']", PASSWORD)
        page.click("button[type='submit']") # Selector might need adjustment
        page.wait_for_load_state("networkidle")
        
        # 2. Go to Reconciliation Page
        print("Navigating to Reconciliation Page...")
        page.goto(CONCILIATION_URL)
        
        # 3. Fill Filters
        # This is strictly hypothetical based on standard Sienge forms. 
        # Selectors MUST be verified with getting the DOM.
        # page.select_option("select[name='accountId']", value=str(account_id))
        # page.fill("input[name='date']", conciliation_date)
        # page.click("button:has-text('Consultar')")
        
        print("WARNING: Bot Logic stopped here. Selectors need to be mapped from real page DOM.")
        print(f"IDs to allow: {matched_ids}")
        
        # Placeholder logic for selecting items
        # for mid in matched_ids:
        #    page.check(f"input[value='{mid}']")
        
        # page.click("button:has-text('Salvar')")
        
        time.sleep(2)
        browser.close()
        print("Bot finished.")

if __name__ == "__main__":
    # Test
    # run_reconciliation([], "1", "2023-01-01")
    pass
