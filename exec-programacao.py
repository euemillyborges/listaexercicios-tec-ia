# EXERCÍCIO 1 - Onboarding de Colaboradores
 
nome = input("Digite o nome: ")
cargo = input("Digite o cargo: ")
 
print("Bem-vindo à ArkeTech,", nome)
print("Cargo:", cargo)
 
 
# EXERCÍCIO 2 - Cálculo de Horas Extras
 
valor_hora = float(input("Valor da hora: "))
horas = float(input("Horas extras: "))
 
total = valor_hora * horas
 
print("Total a pagar:", total)
 
 
# EXERCÍCIO 3 - Reembolso Corporativo
 
transporte = float(input("Transporte: "))
alimentacao = float(input("Alimentação: "))
hospedagem = float(input("Hospedagem: "))
 
total = transporte + alimentacao + hospedagem
 
print(f"Total: R$ {total:.2f}")
 
 
# EXERCÍCIO 4 - Simulador de Margem de Lucro
 
custo = float(input("Custo do produto: "))
 
preco = custo * 1.35
 
print("Preço de venda:", preco)
 
 
# EXERCÍCIO 5 - Validador de Idade
 
ano = int(input("Ano de nascimento: "))
 
idade = 2026 - ano
 
print(idade <= 24)
 
 
# EXERCÍCIO 6 - Controle de Catraca
 
status = input("Status da credencial: ")
 
if status == "ativa":
    print("Acesso Liberado")
else:
    print("Acesso Negado: Procure a portaria")
 
 
# EXERCÍCIO 7 - Aprovação de Crédito
 
faturamento = float(input("Faturamento: "))
 
if faturamento > 100000:
    print("Limite aprovado: R$ 20.000")
elif faturamento >= 50000:
    print("Limite aprovado: R$ 10.000")
else:
    print("Crédito Reprovado")
 
 
# EXERCÍCIO 8 - Auditoria de Desempenho
 
faltas = int(input("Número de faltas: "))
vendas = float(input("Valor das vendas: "))
 
if faltas == 0 and vendas > 50000:
    print("PLR Aprovada")
else:
    print("PLR Negada")
 
 
# EXERCÍCIO 9 - Precificação por Região
 
regiao = input("Digite a região: ").upper()
 
if regiao == "SE" or regiao == "S":
    print("Frete: R$ 15")
elif regiao == "CO":
    print("Frete: R$ 25")
elif regiao == "NE" or regiao == "N":
    print("Frete: R$ 35")
else:
    print("Região inválida")
 
 
# EXERCÍCIO 10 - Alerta de Estoque
 
estoque = int(input("Quantidade em estoque: "))
 
if estoque <= 15:
    print("COMPRA URGENTE")
elif estoque <= 50:
    print("ESTOQUE REGULAR")
else:
    print("ESTOQUE CHEIO")
 
 
# EXERCÍCIO 11 - Menu de Autoatendimento
 
while True:
    matricula = input("Digite sua matrícula: ")
 
    if matricula == "0000":
        break
 
    print("Ponto registrado")
 
 
# EXERCÍCIO 12 - Geração Automática de E-mails
 
nomes = ["ana", "pedro", "maria", "joao"]
 
for nome in nomes:
    print(nome + "@arketech.com")
 
 
# EXERCÍCIO 13 - Bloqueio por Tentativas de Login
 
senha_correta = "Admin123"
tentativas = 0
 
while tentativas < 3:
    senha = input("Digite a senha: ")
 
    if senha == senha_correta:
        print("Login efetuado")
        break
    else:
        tentativas += 1
 
if tentativas == 3:
    print("Conta bloqueada")
 
 
# EXERCÍCIO 14 - Balanço Mensal de Vendas
 
vendas = [12000, 15000, 18000]
total_faturamento = 0
 
for valor in vendas:
    total_faturamento += valor
 
print("Faturamento total:", total_faturamento)