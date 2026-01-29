import os
import sys
import glob
import threading
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from dotenv import load_dotenv

# Import Logic Modules
from sienge_api import list_checking_accounts, get_statements
from bank_parser import parse_ofx, get_account_info
from matcher import match_transactions
from bot_reconcile import run_reconciliation

# Redirect stdout to GUI
class TextRedirector(object):
    def __init__(self, widget, tag="stdout"):
        self.widget = widget
        self.tag = tag

    def write(self, str):
        self.widget.configure(state="normal")
        self.widget.insert("end", str, (self.tag,))
        self.widget.see("end")
        self.widget.configure(state="disabled")
        self.widget.update_idletasks() # Force refresh

    def flush(self):
        pass

class AccountSelectorDialog(tk.Toplevel):
    def __init__(self, parent, accounts):
        super().__init__(parent)
        self.title("Selecione a Conta Sienge")
        self.geometry("800x500")
        self.result = None
        self.accounts = accounts
        
        # Filter Frame
        filter_frame = ttk.Frame(self, padding=10)
        filter_frame.pack(fill=tk.X)
        
        ttk.Label(filter_frame, text="Buscar:").pack(side=tk.LEFT)
        self.search_var = tk.StringVar()
        self.search_var.trace("w", self.filter_list)
        ttk.Entry(filter_frame, textvariable=self.search_var).pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)
        
        # Treeview
        columns = ("bank", "account", "company")
        self.tree = ttk.Treeview(self, columns=columns, show="headings")
        self.tree.heading("bank", text="Banco")
        self.tree.heading("account", text="Conta / Nome")
        self.tree.heading("company", text="Empresa")
        
        self.tree.column("bank", width=150)
        self.tree.column("account", width=350)
        self.tree.column("company", width=250)
        
        self.tree.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        # Populate
        self.populate_tree(self.accounts)
        
        # Convert to list for easier filtering
        self.tree_items = self.accounts

        # Buttons
        btn_frame = ttk.Frame(self, padding=10)
        btn_frame.pack(fill=tk.X)
        ttk.Button(btn_frame, text="Confirmar Seleção", command=self.on_select).pack(side=tk.RIGHT)
        ttk.Button(btn_frame, text="Cancelar", command=self.destroy).pack(side=tk.RIGHT, padx=5)

    def populate_tree(self, items):
        for i in self.tree.get_children():
            self.tree.delete(i)
        for acc in items:
            self.tree.insert("", tk.END, values=(acc.get('bankName'), acc.get('accountName'), acc.get('companyName')), tags=(str(acc),))

    def filter_list(self, *args):
        search = self.search_var.get().lower()
        filtered = [acc for acc in self.accounts if search in str(acc).lower()]
        self.populate_tree(filtered)

    def on_select(self):
        sel = self.tree.selection()
        if not sel:
            messagebox.showwarning("Atenção", "Selecione uma linha.")
            return
        
        # Find the account object (brute force or better index logic needed)
        # Using item values to re-find in list or similar strategy
        item = self.tree.item(sel[0])
        vals = item['values']
        # Simple match
        found = next((a for a in self.accounts if a.get('accountName') == vals[1]), None)
        self.result = found
        self.destroy()

class SiengeApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Conciliador Sienge - Automação")
        self.geometry("900x650")
        
        load_dotenv()
        
        self.current_dir = os.getcwd()
        self.accounts = []
        
        self._setup_ui()
        self._load_accounts_async()

    def _setup_ui(self):
        # Header
        header = ttk.Frame(self, padding=10)
        header.pack(fill=tk.X)
        ttk.Label(header, text="🤖 Robô Conciliador Sienge", font=("Helvetica", 16, "bold")).pack(side=tk.LEFT)
        
        # Folder Section
        folder_frame = ttk.LabelFrame(self, text="Pasta de Arquivos (.OFX)", padding=10)
        folder_frame.pack(fill=tk.X, padx=10, pady=5)
        
        self.lbl_folder = ttk.Label(folder_frame, text=self.current_dir)
        self.lbl_folder.pack(side=tk.LEFT, fill=tk.X, expand=True)
        ttk.Button(folder_frame, text="Mudar Pasta 📂", command=self.change_folder).pack(side=tk.RIGHT)
        
        # Files Section
        self.lbl_files = ttk.Label(self, text="Calculando arquivos...", font=("Arial", 10))
        self.lbl_files.pack(padx=10, anchor="w")
        self.refresh_file_count()
        
        # Buttons Section
        action_frame = ttk.Frame(self, padding=20)
        action_frame.pack(fill=tk.X)
        
        self.btn_batch = ttk.Button(action_frame, text="⚡ PROCESSAR TODOS (Automático)", command=self.run_batch)
        self.btn_batch.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5, ipady=10)
        
        self.btn_manual = ttk.Button(action_frame, text="👤 Selecionar Manualmente", command=self.run_manual)
        self.btn_manual.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5, ipady=10)
        
        # Log Section
        log_frame = ttk.LabelFrame(self, text="Log de Execução", padding=5)
        log_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        self.log_text = tk.Text(log_frame, height=10, state="disabled", bg="#f0f0f0")
        self.log_text.pack(fill=tk.BOTH, expand=True)
        
        # Redirect Prints
        sys.stdout = TextRedirector(self.log_text)

    def log(self, text):
        print(text)

    def refresh_file_count(self):
        count = len(glob.glob(os.path.join(self.current_dir, "*.ofx")))
        self.lbl_files.config(text=f"Arquivos OFX encontrados na pasta: {count}")

    def change_folder(self):
        d = filedialog.askdirectory(initialdir=self.current_dir)
        if d:
            self.current_dir = d
            self.lbl_folder.config(text=d)
            self.refresh_file_count()
            self.log(f"Pasta alterada para: {d}")

    def _load_accounts_async(self):
        def _load():
            self.log("Carregando lista de contas do Sienge... Aguarde.")
            try:
                self.accounts = list_checking_accounts()
                self.log(f"Sucesso! {len(self.accounts)} contas carregadas.")
            except Exception as e:
                self.log(f"Erro ao carregar contas: {e}")
        
        threading.Thread(target=_load, daemon=True).start()

    def normalize_account_str(self, s):
        if not s: return ""
        return "".join(filter(str.isdigit, s))

    def run_reconcile_logic(self, ofx_file, account):
        try:
            print(f"\n>>> Processando: {os.path.basename(ofx_file)}")
            print(f"    Conta Sienge: {account['accountName']}")
            
            # Logic from old main.py
            bank_txs = parse_ofx(ofx_file)
            if not bank_txs:
                print("    Erro: Falha ao ler OFX.")
                return

            dates = [tx['date'] for tx in bank_txs]
            sienge_txs = get_statements(min(dates), max(dates), account.get('accountNumber'), account.get('companyId'))
            print(f"    Sienge: {len(sienge_txs)} lançamentos.")
            
            matched_ids = match_transactions(sienge_txs, bank_txs)
            print(f"    Matches: {len(matched_ids)} conciliáveis.")
            
            if matched_ids:
                print("    Iniciando robô de clique...")
                # HEADLESS check
                # We can force headless=False for visual feedback as requested by user previously
                os.environ["HEADLESS"] = "False" 
                run_reconciliation(matched_ids, account.get('accountNumber'), max(dates))
                print("    Concluído com sucesso.")
            else:
                print("    Nada a conciliar.")
                
        except Exception as e:
            print(f"    ERRO CRÍTICO: {e}")

    def run_batch(self):
        if not self.accounts:
            messagebox.showerror("Erro", "Lista de contas ainda não carregada.")
            return

        ofx_files = glob.glob(os.path.join(self.current_dir, "*.ofx"))
        if not ofx_files:
            messagebox.showwarning("Atenção", "Nenhum arquivo .OFX encontrado na pasta.")
            return

        def _batch_thread():
            self.btn_batch.config(state="disabled")
            self.btn_manual.config(state="disabled")
            print("\n--- INICIANDO LOTE ---")
            
            for f in ofx_files:
                bank_id, acct_num = get_account_info(f)
                if not acct_num:
                    print(f"PULANDO {os.path.basename(f)}: Sem conta no arquivo.")
                    continue
                
                norm_ofx = self.normalize_account_str(acct_num)
                found = None
                for s_acc in self.accounts:
                    s_num = self.normalize_account_str(s_acc.get('accountNumber'))
                    if s_num and norm_ofx and (s_num in norm_ofx or norm_ofx in s_num):
                        if abs(len(s_num) - len(norm_ofx)) < 5:
                            found = s_acc
                            break
                            
                if found:
                    self.run_reconcile_logic(f, found)
                else:
                    print(f"ALERTA: Nenhuma conta Sienge encontrada para {acct_num}")
            
            print("\n--- LOTE FINALIZADO ---")
            messagebox.showinfo("Fim", "Processamento concluído!")
            self.btn_batch.config(state="normal")
            self.btn_manual.config(state="normal")

        threading.Thread(target=_batch_thread, daemon=True).start()

    def run_manual(self):
        if not self.accounts:
            messagebox.showerror("Erro", "Lista de contas ainda não carregada.")
            return
            
        # 1. Select File
        f = filedialog.askopenfilename(initialdir=self.current_dir, filetypes=[("OFX Files", "*.ofx")])
        if not f: return
        
        # 2. Select Account
        dlg = AccountSelectorDialog(self, self.accounts)
        self.wait_window(dlg)
        
        if dlg.result:
            target_acc = dlg.result
            
            def _manual_thread():
                self.btn_batch.config(state="disabled")
                self.btn_manual.config(state="disabled")
                self.run_reconcile_logic(f, target_acc)
                messagebox.showinfo("Fim", "Processo finalizado!")
                self.btn_batch.config(state="normal")
                self.btn_manual.config(state="normal")
                
            threading.Thread(target=_manual_thread, daemon=True).start()

if __name__ == "__main__":
    app = SiengeApp()
    app.mainloop()