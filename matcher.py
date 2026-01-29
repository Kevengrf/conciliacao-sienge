from datetime import datetime, timedelta

def match_transactions(sienge_list, bank_list, tolerance_days=1):
    """
    Matches Sienge transactions with Bank transactions based on amount and date.
    Returns a list of Sienge Transaction IDs to be reconciled.
    """
    matched_ids = []
    
    # Create a copy of bank list to avoid double matching
    bank_pool = bank_list.copy()
    
    print(f"Starting matching process: {len(sienge_list)} Sienge Items vs {len(bank_list)} Bank Items")

    for s_item in sienge_list:
        # Skip if already reconciled (just in case API returns them)
        if s_item.get('reconciliationDate'):
            continue
            
        s_date_str = s_item.get('date')
        s_amount = s_item.get('value')
        s_id = s_item.get('id')
        
        s_date = datetime.strptime(s_date_str, "%Y-%m-%d").date()
        
        match_found = None
        
        for b_item in bank_pool:
            b_date_str = b_item['date']
            b_amount = b_item['amount']
            
            b_date = datetime.strptime(b_date_str, "%Y-%m-%d").date()
            
            # Check Amount (Exact match)
            # Note: Sienge uses positive for Income, negative for Expense? 
            # Need to verify sign convention usually. 
            # Assuming here that both use same sign convention or we compare abs values if direction implies type.
            # Usually OFX: -100.00 for debit. Sienge might be same.
            
            if abs(s_amount - b_amount) < 0.01: # Float comparison
                # Check Date Tolerance
                diff = abs((s_date - b_date).days)
                if diff <= tolerance_days:
                    match_found = b_item
                    break
        
        if match_found:
            print(f"MATCH FOUND! Sienge ID {s_id} ({s_amount}) <=> Bank ID {match_found['id']}")
            matched_ids.append(s_id)
            bank_pool.remove(match_found)
        else:
            # print(f"No match for Sienge Item {s_id} ({s_amount})")
            pass
            
    return matched_ids
