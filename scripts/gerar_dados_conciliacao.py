"""Gera dados FICTÍCIOS para o notebook de conciliação (extrato tipo SIAFEM x controle interno).

Nenhum dado real: credores, números de NE e de OB são inventados.
Uso: python scripts/gerar_dados_conciliacao.py
Saída: dados/siafem_exemplo.csv e dados/controle_exemplo.csv (separador ";", decimal ",").
"""
import csv
import random
from datetime import date, timedelta
from pathlib import Path

random.seed(42)
PASTA = Path(__file__).resolve().parent.parent / "dados"
CREDORES = ["Alfa Papelaria", "Beta Limpeza", "Gama Informática", "Delta Transportes",
            "Ômega Manutenção", "Sigma Alimentos", "Lambda Gráfica", "Kappa Serviços"]


def br(valor):
    return f"{valor:.2f}".replace(".", ",")


def data_br(d):
    return d.strftime("%d/%m/%Y")


# 40 empenhos conferidos, pagos entre jan e mar de 2026
controle, siafem = [], []
for i in range(1, 41):
    ne = f"2026NE{i:05d}"
    credor = random.choice(CREDORES)
    valor = round(random.uniform(300, 9000), 2)
    pago = date(2026, 1, 5) + timedelta(days=random.randint(0, 80))
    controle.append([ne, data_br(pago), credor, valor, "Pago"])
    siafem.append([f"2026OB{i:05d}", data_br(pago), ne, credor, valor])

# Divergências plantadas (os números abaixo são posições na lista, base 0)
siafem[4][4] = round(siafem[4][4] + 150.00, 2)          # valor diferente
siafem[11][4] = round(siafem[11][4] - 0.40, 2)           # diferença pequena
siafem[19][4] = round(siafem[19][4] * 1.10, 2)           # 10% a mais
controle[7][1] = "01/02/2026"; siafem[7][1] = "30/01/2026"    # virada de mês
controle[23][1] = "01/03/2026"; siafem[23][1] = "27/02/2026"  # virada de mês
siafem.append(["2026OB00041", siafem[15][1], siafem[15][2], siafem[15][3], siafem[15][4]])  # OB em duplicidade
siafem.append(["2026OB00042", "18/02/2026", "2026NE00101", "Gama Informática", 2350.00])    # só no SIAFEM
siafem.append(["2026OB00043", "09/03/2026", "2026NE00102", "Beta Limpeza", 780.50])         # só no SIAFEM
controle.append(["2026NE00201", "12/02/2026", "Kappa Serviços", 1990.00, "Pago"])           # só no controle
controle.append(["2026NE00202", "20/03/2026", "Alfa Papelaria", 415.75, "Pago"])            # só no controle
# NE paga em duas parcelas legítimas (duas OBs, uma linha no controle)
ne_parc = "2026NE00301"
controle.append([ne_parc, "10/03/2026", "Delta Transportes", 5000.00, "Pago"])
siafem.append(["2026OB00044", "10/03/2026", ne_parc, "Delta Transportes", 3000.00])
siafem.append(["2026OB00045", "10/03/2026", ne_parc, "Delta Transportes", 2000.00])


def gravar(nome, cabecalho, linhas, col_valor):
    with open(PASTA / nome, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, delimiter=";")
        w.writerow(cabecalho)
        for l in linhas:
            l = list(l)
            l[col_valor] = br(l[col_valor])
            w.writerow(l)


gravar("siafem_exemplo.csv", ["ob", "data_ob", "ne", "credor", "valor"], siafem, 4)
gravar("controle_exemplo.csv", ["ne", "data_pagamento", "credor", "valor", "situacao"], controle, 3)
print(f"siafem: {len(siafem)} linhas | controle: {len(controle)} linhas")
