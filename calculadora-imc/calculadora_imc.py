# Calculadora de IMC Completa
# Autor: Miguel Baldon
# GitHub: github.com/Baldonnnnn

def calcular_imc(peso, altura):
    return round(peso / (altura ** 2), 2)


def classificar_imc(imc):
    if imc < 18.5:
        return "Abaixo do peso", "🔵"
    elif imc < 25.0:
        return "Peso normal", "🟢"
    elif imc < 30.0:
        return "Sobrepeso", "🟡"
    elif imc < 35.0:
        return "Obesidade Grau I", "🟠"
    elif imc < 40.0:
        return "Obesidade Grau II", "🔴"
    else:
        return "Obesidade Grau III", "⛔"


def peso_ideal(altura):
    minimo = round(18.5 * (altura ** 2), 1)
    maximo = round(24.9 * (altura ** 2), 1)
    return minimo, maximo


def historico_imc(registros):
    if not registros:
        return
    print("\n📊 Histórico de IMC:")
    print("-" * 30)
    for i, r in enumerate(registros, 1):
        print(f"  {i}. IMC: {r['imc']} — {r['classificacao']}")


def main():
    registros = []

    print("=" * 45)
    print("       CALCULADORA DE IMC COMPLETA")
    print("=" * 45)

    while True:
        try:
            nome = input("\nSeu nome: ")
            peso = float(input("Peso (kg): "))
            altura = float(input("Altura (m): "))

            if peso <= 0 or altura <= 0:
                print("❌ Valores devem ser positivos!")
                continue

            imc = calcular_imc(peso, altura)
            classificacao, emoji = classificar_imc(imc)
            p_min, p_max = peso_ideal(altura)

            print(f"\n{'=' * 45}")
            print(f"  Resultado para {nome}:")
            print(f"  IMC: {imc} {emoji}")
            print(f"  Classificação: {classificacao}")
            print(f"  Peso ideal para sua altura: {p_min}kg — {p_max}kg")
            print(f"{'=' * 45}")

            registros.append({"nome": nome, "imc": imc, "classificacao": classificacao})

        except ValueError:
            print("❌ Digite valores numéricos válidos!")
            continue

        historico_imc(registros)

        continuar = input("\nCalcular outro? (s/n): ").lower()
        if continuar != "s":
            print(f"\nTotal de cálculos realizados: {len(registros)}")
            break


if __name__ == "__main__":
    main()
