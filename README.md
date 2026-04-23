# 🏦 Sistema Bancário em Python (CLI)

Este projeto é um exercício prático de Python que simula um sistema bancário simples executado via linha de comando (CLI). Ele permite cadastrar usuários, criar contas bancárias e realizar operações básicas como depósito, saque e consulta de extrato.

---

## 📌 Funcionalidades

O sistema oferece as seguintes operações:

- 👤 **Cadastro de usuário**
- 🏦 **Criação de conta bancária**
- 💰 **Depósito em conta**
- 💸 **Saque com limite diário**
- 📄 **Extrato por conta**
- 📊 **Extrato consolidado por usuário**
- 💵 **Consulta de saldo**
- ℹ️ **Informações de conta**
- 📋 **Informações de usuário**

---

## 🧠 Regras de Negócio

- Cada usuário é identificado por um **CPF único**
- Um usuário pode possuir **múltiplas contas**
- Cada conta possui:
  - Agência (fixa: `0001`)
  - Número da conta (auto incremental)
  - Saldo
  - Limite de saque
  - Quantidade máxima de saques

- Saques:
  - Devem ser **valores positivos**
  - Respeitam o **limite de saques**
  - Não podem exceder o saldo disponível

- Depósitos:
  - Devem ser **valores positivos**

- Valores monetários:
  - Aceitam até **2 casas decimais**

---

## 🛠️ Tecnologias Utilizadas

- Python 3.x
- Execução em terminal (CLI)
- Estruturas nativas:
  - Listas
  - Dicionários
  - Funções

---

## ▶️ Como Executar

1. Clone o repositório:

```bash
git clone https://github.com/seu-usuario/seu-repositorio.git
```

2. Acesse a pasta do projeto:

```bash
cd seu-repositorio
```

3. Execute o programa:

```bash
python app.py
```

---

## 💻 Exemplo de Uso

```
[cc] Criar conta
[us] Criar usuario
[d] Depositar
[s] Sacar
[ec] Extrato por conta
[eu] Extrato por usuário
[sd] Saldo de conta
[ic] Informações da conta
[iu] Informações de usuário
[q] Sair
```

---

## 📁 Estrutura do Projeto

```
📦 projeto
 ┣ 📜 app.py
 ┣ 📜 .gitignore
 ┗ 📜 README.md
```

---

## 📚 Objetivo do Projeto

Este projeto foi desenvolvido com fins educacionais para praticar:

- Lógica de programação
- Manipulação de estruturas de dados
- Organização de código em funções
- Validação de entradas do usuário
- Simulação de regras de negócio

---

## 📄 Licença

Este projeto é de uso livre para fins educacionais.

---
