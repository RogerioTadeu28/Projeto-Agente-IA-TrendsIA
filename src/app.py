import os
from src.client import gerar_resumo


def main():
    print("=== Resumidor Inteligente de Textos ===", flush=True)

    texto = os.getenv("P0_INPUT")

    if not texto:
        texto = input("\nDigite o texto que deseja resumir:\n")

    try:
        resumo = gerar_resumo(texto)

        print("\n=== RESUMO GERADO ===", flush=True)
        print(resumo, flush=True)

    except (ValueError, RuntimeError) as erro:
        print(f"\nErro: {erro}", flush=True)


if __name__ == "__main__":
    main()
