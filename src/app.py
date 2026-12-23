from src.client import gerar_resumo


def main():
    print("=== Resumidor Inteligente de Textos ===")

    texto = input("\nDigite o texto que deseja resumir:\n")

    try:
        resumo = gerar_resumo(texto)

        print("\n=== RESUMO GERADO ===")
        print(resumo)

    except (ValueError, RuntimeError) as erro:
        print(f"\nErro: {erro}")


if __name__ == "__main__":
    main()