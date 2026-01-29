from ofxparse import OfxParser
import os

def parse_ofx(file_path):
    """
    Parses an OFX file and returns a list of transactions.
    """
    if not os.path.exists(file_path):
        print(f"File not found: {file_path}")
        return None

    try:
        with open(file_path, encoding='latin-1') as fileobj:
            ofx = OfxParser.parse(fileobj)
            
        account = ofx.account
        print(f"Account: {account.number} | Bank: {account.routing_number}")
        print(f"Statement Start: {account.statement.start_date} | End: {account.statement.end_date}")
        
        transactions = []
        for tx in account.statement.transactions:
            transactions.append({
                'date': tx.date.date().isoformat(),
                'amount': float(tx.amount),
                'id': tx.id,
                'memo': tx.memo
            })
            
        return transactions

    except Exception as e:
        print(f"Error parsing OFX: {e}")
        return None

def get_account_info(file_path):
    """
    Returns (bank_id, account_id) from OFX file.
    """
    if not os.path.exists(file_path):
        return None, None

    try:
        # Try finding encoding
        encoding = 'latin-1'
        with open(file_path, encoding=encoding) as fileobj:
            ofx = OfxParser.parse(fileobj)
            return ofx.account.routing_number, ofx.account.number
    except Exception:
        # Fallback or simple error
        return None, None

if __name__ == "__main__":
    # Test specific file
    # print(parse_ofx("sample.ofx"))
    pass
