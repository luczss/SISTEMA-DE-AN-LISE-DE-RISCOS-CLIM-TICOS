# SISTEMA DE ANÁLISE DE RISCOS CLIMÁTICOS

def calcular_risco(chuva, umidade, temperatura):
    pontos = 0

    # Análise da chuva
    if chuva >= 100:
        pontos += 3
    elif chuva >= 50:
        pontos += 2

    # Análise da umidade
    if umidade >= 80:
        pontos += 2

    # Análise da temperatura
    if temperatura >= 35:
        pontos += 3

    return pontos


def classificar_risco(pontos):
    if pontos <= 2:
        return "Baixo"
    elif pontos <= 5:
        return "Moderado"
    elif pontos <= 8:
        return "Alto"
    else:
        return "Crítico"


def recomendacao(risco):
    match risco:
        case "Baixo":
            return "Condições estáveis. Continue acompanhando o clima."

        case "Moderado":
            return "Atenção. Monitore as condições climáticas."

        case "Alto":
            return "Alerta! Existe possibilidade de eventos climáticos perigosos."

        case "Crítico":
            return "ALERTA MÁXIMO! Procure um local seguro e siga as orientações das autoridades."

        case _:
            return "Risco desconhecido."


# Lista para armazenar as regiões
regioes = []

print("=" * 45)
print("      SISTEMA DE RISCOS CLIMÁTICOS")
print("=" * 45)

continuar = "s"

while continuar == "s":

    regiao = input("\nDigite o nome da região: ")

    temperatura = float(input("Digite a temperatura (°C): "))
    chuva = float(input("Digite a quantidade de chuva (mm): "))
    umidade = float(input("Digite a umidade do ar (%): "))

    # Calcula o risco
    pontos = calcular_risco(chuva, umidade, temperatura)

    # Classifica o risco
    risco = classificar_risco(pontos)

    # Obtém recomendação
    mensagem = recomendacao(risco)

    # Armazena os dados
    regioes.append([regiao, temperatura, chuva, umidade, pontos, risco])

    print("\n" + "-" * 45)
    print("RESULTADO DA ANÁLISE")
    print("-" * 45)

    print(f"Região: {regiao}")
    print(f"Temperatura: {temperatura:.1f} °C")
    print(f"Chuva: {chuva:.1f} mm")
    print(f"Umidade: {umidade:.1f}%")
    print(f"Pontuação de risco: {pontos}")
    print(f"Nível de risco: {risco}")
    print(f"Recomendação: {mensagem}")

    continuar = input("\nDeseja analisar outra região? (s/n): ").lower()


# Relatório final
print("\n")
print("=" * 55)
print("              RELATÓRIO FINAL")
print("=" * 55)

for regiao in regioes:
    print(
        f"Região: {regiao[0]} | "
        f"Temperatura: {regiao[1]:.1f}°C | "
        f"Chuva: {regiao[2]:.1f}mm | "
        f"Umidade: {regiao[3]:.1f}% | "
        f"Risco: {regiao[5]}"
    )

print("=" * 55)
print("Análise finalizada.")