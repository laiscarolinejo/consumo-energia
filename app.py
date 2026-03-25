# Calculadora de Consumo Elétrico

# Entrada de dados
aparelho = input("Digite o nome do aparelho: ")
potencia = float(input("Digite a potência (W): "))
horas_dia = float(input("Digite as horas de uso por dia: "))

# Cálculo do consumo mensal
consumo_mensal = (potencia * horas_dia * 30) / 1000

# Saída
print("\n=== Resultado ===")
print("Aparelho:", aparelho)
print("Consumo mensal: {:.2f} kWh".format(consumo_mensal))