import csv
import tempfile
import unittest
from pathlib import Path

from estoque import Estoque, centavos


class EstoqueTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.path = Path(self.tmp.name) / "test.db"
        self.stock = Estoque(self.path)

    def tearDown(self):
        self.stock.fechar()
        self.tmp.cleanup()

    def item(self, modelo="iPhone demonstrativo"):
        self.stock.cadastrar("IP-01", modelo, 3, "1000,10", "1300.25")

    def test_venda_persistencia_e_lucro(self):
        self.item()
        self.assertEqual(self.stock.vender("ip-01", 2), 260050)
        self.stock.fechar()
        self.stock = Estoque(self.path)
        self.assertEqual(self.stock.resumo(), {"unidades": 1, "custo_estoque": 100010,
                                              "faturamento": 260050, "lucro_bruto": 60030})

    def test_estoque_insuficiente_nao_registra_venda(self):
        self.item()
        with self.assertRaises(ValueError):
            self.stock.vender("IP-01", 4)
        self.assertEqual(self.stock.resumo()["faturamento"], 0)
        self.assertEqual(self.stock.listar()[0]["quantidade"], 3)

    def test_sku_duplicado_preserva_produto(self):
        self.item()
        with self.assertRaises(ValueError):
            self.item("Outro modelo")
        self.assertEqual(len(self.stock.listar()), 1)
        self.assertEqual(self.stock.listar()[0]["modelo"], "iPhone demonstrativo")

    def test_quantidades_invalidas(self):
        self.item()
        for invalid in (0, -1, "1.5", True, "NaN"):
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                self.stock.vender("IP-01", invalid)

    def test_valores_invalidos_e_centavos(self):
        self.assertEqual(centavos("0.29"), 29)
        for invalid in ("NaN", "Infinity", "-1", "1.001", "1.000,00"):
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                centavos(invalid)

    def test_pesquisa_literal_e_csv_seguro(self):
        self.item("=HYPERLINK(\"exemplo\")")
        self.assertEqual(len(self.stock.listar("%")), 0)
        self.assertEqual(len(self.stock.listar("ip-01")), 1)
        output = Path(self.tmp.name) / "estoque.csv"
        self.stock.exportar(output)
        with output.open(encoding="utf-8-sig", newline="") as f:
            rows = list(csv.reader(f, delimiter=";"))
        self.assertTrue(rows[1][1].startswith("'="))
        self.assertEqual(rows[1][3], "1000.10")

    def test_resumo_vazio(self):
        self.assertEqual(sum(self.stock.resumo().values()), 0)


if __name__ == "__main__":
    unittest.main()
