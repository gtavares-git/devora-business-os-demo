"""Demonstração de um contrato textual estrito com aritmética decimal."""
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

REGRA = Path(__file__).with_name("regra.md")
FORMULA = "Preço = custo / (1 - margem - taxa)"


def validar(texto: str) -> None:
    linhas = [linha.strip() for linha in texto.splitlines()
              if linha.strip().startswith("Preço")]
    if linhas != [FORMULA]:
        raise ValueError("Fórmula ausente, duplicada ou divergente")


def calcular(texto: str, custo: Decimal, margem: Decimal, taxa: Decimal) -> Decimal:
    validar(texto)
    for valor in (custo, margem, taxa):
        if not isinstance(valor, Decimal) or not valor.is_finite() or valor < 0:
            raise ValueError("Use valores decimais finitos e não negativos")
    divisor = 1 - margem - taxa
    if divisor <= 0:
        raise ValueError("Margem e taxa devem somar menos de 100%")
    return (custo / divisor).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


if __name__ == "__main__":
    resultado = calcular(REGRA.read_text(encoding="utf-8"), Decimal("12"),
                         Decimal("0.25"), Decimal("0.15"))
    print(f"Preço simulado: R$ {resultado}".replace(".", ","))
