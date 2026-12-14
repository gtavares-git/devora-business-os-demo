import unittest
from decimal import Decimal as D

from preco import REGRA, calcular

TEXTO = REGRA.read_text(encoding="utf-8")
LINHA = "Preço = custo / (1 - margem - taxa)"


class TestPreco(unittest.TestCase):
    def test_exemplo(self):
        self.assertEqual(calcular(TEXTO, D(12), D(".25"), D(".15")), D("20.00"))

    def test_arredondamento(self):
        self.assertEqual(calcular(TEXTO, D(10), D(".1"), D(".2")), D("14.29"))

    def test_sem_percentuais(self):
        self.assertEqual(calcular(TEXTO, D(9), D(0), D(0)), D("9.00"))

    def test_divisor_invalido(self):
        for margem in (D(".8"), D(".9")):
            with self.subTest(margem=margem), self.assertRaisesRegex(ValueError, "100%"):
                calcular(TEXTO, D(12), margem, D(".2"))

    def test_entradas_invalidas(self):
        for valor in (D("-1"), D("NaN"), D("Infinity"), True, "1"):
            for posicao in range(3):
                args = [D(12), D(".2"), D(".1")]
                args[posicao] = valor
                with self.subTest(args=args), self.assertRaisesRegex(ValueError, "finitos"):
                    calcular(TEXTO, *args)

    def test_mutacoes_do_documento(self):
        self.assertEqual(TEXTO.count(LINHA), 1)
        for troca in ("", LINHA + "\n" + LINHA, LINHA.replace("/", "*"),
                      LINHA.replace("- taxa", "+ taxa"), LINHA.replace("1", "2")):
            with self.subTest(troca=troca), self.assertRaisesRegex(ValueError, "Fórmula"):
                calcular(TEXTO.replace(LINHA, troca), D(12), D(".25"), D(".15"))
