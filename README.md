# 🤖 Conciliador Bancário Sienge - Guia do Usuário

Bem-vinda! Este robô foi criado para facilitar o seu dia a dia, automatizando a tarefa repetitiva de conciliar extratos bancários no Sienge.

---

## ✅ Antes de Começar (Checklist)
Certifique-se de que tudo está pronto antes de rodar o robô:

- [ ] **Extrato Baixado**: Você já baixou o arquivo `.OFX` no site do banco?
- [ ] **Sienge Fechado**: É recomendável não estar mexendo na tela de conciliação do Sienge enquanto o robô trabalha.
- [ ] **Senha Atualizada**: Se você trocou sua senha do Sienge recentemente, avise o suporte técnico para atualizar o robô.

---

## 🚀 Como Usar: Passo a Passo

### 1. Preparação
Coloque o arquivo **OFX** que você baixou dentro desta pasta (ou em uma pasta de sua preferência).

### 2. Iniciar o Robô
Dê dois cliques no ícone **`run.bat`** (ou `run`).

### 3. A Janela do Robô
Uma janela visual abrirá (como um programa normal) com o título **"Conciliador Sienge"**.

Nela você tem duas opções principais:

#### **A) PROCESSAR TODOS (Automático ⚡)**
Clique neste botão para o robô ler todos os arquivos da pasta e fazer tudo sozinho.

#### **B) Selecionar Manualmente 👤**
Se quiser conciliar apenas um arquivo específico:
1.  Clique no botão.
2.  O Windows pedirá para você selecionar o arquivo `.OFX`.
3.  Uma nova janela abrirá com a **Lista de Contas**.
4.  **Digite o nome** da obra ou banco na caixa de busca para filtrar.
5.  Clique na linha desejada e aperte "Confirmar".

### 4. A Mágica Acontece ✨
Após o clique, o robô vai:
1.  Abrir o navegador (Chrome).
2.  Entrar no Sienge e fazer Login.
3.  Navegar até **Financeiro > Conciliação Manual**.
4.  Selecionar a conta escolhida.
5.  **Marcar as caixinhas** ☑️ de todos os itens que baterem (Valor e Data).
6.  Salvar o trabalho.

> **Nota sobre Contas**: O robô criou um arquivo chamado `RESUMO_CONTAS_APOIO.txt` com base nos seus PDFs, para você ter uma referência rápida dos números das contas.

> **Importante**: Não mexa no mouse ou teclado enquanto o navegador estiver aberto fazendo o trabalho. Espere ele fechar sozinho.

---

## ❓ Dúvidas Comuns

**"O robô avisou que não encontrou conta Sienge para o arquivo."**
Isso acontece se o número da conta no arquivo OFX for muito difente do cadastro no Sienge.
*   *Solução*: Use a **Opção 1 (Manual)** e diga você mesma qual é a conta certa.

**"Ele não marcou um item que deveria estar conciliado."**
O robô é conservador. Se o valor for diferente por 1 centavo, ou se a data for muito distante (mais de 2 dias de diferença), ele não marca por segurança.
*   *Solução*: Faça esses casos pontuais manualmente depois.

**"Posso usar o computador enquanto ele roda?"**
Pode, mas evite minimizar a janela do navegador que o robô abriu. Deixe ele trabalhar num canto da tela.

---
*Desenvolvido pela Equipe de TI - Versão 1.0*
