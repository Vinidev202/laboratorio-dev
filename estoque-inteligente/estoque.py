"""Controle local de estoque e vendas. Python 3.10+, sem dependências externas."""

import argparse
import csv
import re
import sqlite3
from decimal import Decimal, InvalidOperation
from pathlib import Path


def centavos(value):
    """Converte um valor decimal explícito em centavos, sem arredondamento oculto."""
    try:
        amount = Decimal(str(value).replace(",", "."))
    except InvalidOperation as exc:
        raise ValueError("Use um valor como 1499.90 ou 1499,90, sem separador de milhar.") from exc
    if not amount.is_finite() or amount < 0 or amount > Decimal("100000000"):
        raise ValueError("O valor deve estar entre 0 e 100 milhões.")
    if amount * 100 != (amount * 100).to_integral_value():
        raise ValueError("Use no máximo duas casas decimais.")
    return int(amount * 100)


def quantidade(value, minimo=0):
    if isinstance(value, bool) or not re.fullmatch(r"\d+", str(value)):
        raise ValueError("A quantidade deve ser um número inteiro.")
    result = int(value)
    if not minimo <= result <= 1000000:
        raise ValueError(f"A quantidade deve estar entre {minimo} e 1000000.")
    return result


def moeda(cents):
    return f"R$ {cents / 100:,.2f}".replace(",", "_").replace(".", ",").replace("_", ".")


class Estoque:
    def __init__(self, arquivo="estoque.db"):
        self.db = sqlite3.connect(arquivo)
        self.db.row_factory = sqlite3.Row
        self.db.execute("PRAGMA foreign_keys = ON")
        self.db.executescript("""
            CREATE TABLE IF NOT EXISTS produtos (
                sku TEXT PRIMARY KEY,
                modelo TEXT NOT NULL,
                quantidade INTEGER NOT NULL CHECK(quantidade >= 0),
                custo INTEGER NOT NULL CHECK(custo >= 0),
                preco INTEGER NOT NULL CHECK(preco >= 0)
            );
            CREATE TABLE IF NOT EXISTS vendas (
                id INTEGER PRIMARY KEY,
                sku TEXT NOT NULL REFERENCES produtos(sku),
                quantidade INTEGER NOT NULL CHECK(quantidade > 0),
                custo_unitario INTEGER NOT NULL,
                preco_unitario INTEGER NOT NULL,
                criado_em TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%SZ','now'))
            );
        """)

    def fechar(self):
        self.db.close()

    def cadastrar(self, sku, modelo, unidades, custo, preco):
        sku = sku.strip().upper()
        modelo = modelo.strip()
        if not re.fullmatch(r"[A-Z0-9][A-Z0-9-]{1,23}", sku):
            raise ValueError("SKU: use 2 a 24 letras, números ou hífens.")
        if not modelo or len(modelo) > 100:
            raise ValueError("O modelo deve ter de 1 a 100 caracteres.")
        values = (sku, modelo, quantidade(unidades), centavos(custo), centavos(preco))
        try:
            with self.db:
                self.db.execute("INSERT INTO produtos VALUES (?, ?, ?, ?, ?)", values)
        except sqlite3.IntegrityError as exc:
            raise ValueError("Já existe um produto com esse SKU.") from exc

    def listar(self, busca=""):
        return self.db.execute(
            "SELECT * FROM produtos WHERE instr(lower(modelo), lower(?)) > 0 "
            "OR instr(lower(sku), lower(?)) > 0 ORDER BY modelo, sku", (busca, busca)
        ).fetchall()

    def vender(self, sku, unidades):
        sku, unidades = sku.strip().upper(), quantidade(unidades, 1)
        with self.db:
            updated = self.db.execute(
                "UPDATE produtos SET quantidade = quantidade - ? "
                "WHERE sku = ? AND quantidade >= ?", (unidades, sku, unidades)
            )
            if updated.rowcount != 1:
                raise ValueError("Produto não encontrado ou estoque insuficiente.")
            item = self.db.execute("SELECT * FROM produtos WHERE sku = ?", (sku,)).fetchone()
            self.db.execute(
                "INSERT INTO vendas(sku, quantidade, custo_unitario, preco_unitario) VALUES (?, ?, ?, ?)",
                (sku, unidades, item["custo"], item["preco"])
            )
        return unidades * item["preco"]

    def resumo(self):
        stock = self.db.execute(
            "SELECT coalesce(sum(quantidade),0) unidades, "
            "coalesce(sum(quantidade*custo),0) custo_estoque FROM produtos"
        ).fetchone()
        sales = self.db.execute(
            "SELECT coalesce(sum(quantidade*preco_unitario),0) faturamento, "
            "coalesce(sum(quantidade*(preco_unitario-custo_unitario)),0) lucro_bruto FROM vendas"
        ).fetchone()
        return dict(stock) | dict(sales)

    def exportar(self, arquivo):
        def segura(value):
            # Evita que descrições sejam interpretadas como fórmulas em planilhas.
            if isinstance(value, str) and value.lstrip().startswith(("=", "+", "-", "@")):
                return "'" + value
            return value

        with open(arquivo, "w", encoding="utf-8-sig", newline="") as output:
            writer = csv.writer(output, delimiter=";")
            writer.writerow(["sku", "modelo", "quantidade", "custo_brl", "preco_brl"])
            for p in self.listar():
                writer.writerow([p["sku"], segura(p["modelo"]), p["quantidade"],
                                 f'{p["custo"] / 100:.2f}', f'{p["preco"] / 100:.2f}'])


def main():
    parser = argparse.ArgumentParser(description="Estoque Inteligente · gestão local de produtos")
    parser.add_argument("--db", default="estoque.db", help="Caminho do banco SQLite")
    commands = parser.add_subparsers(dest="comando", required=True)
    add = commands.add_parser("cadastrar", help="Cadastra um produto")
    for flag in ("sku", "modelo", "quantidade", "custo", "preco"):
        add.add_argument("--" + flag, required=True)
    listing = commands.add_parser("listar", help="Lista e pesquisa produtos")
    listing.add_argument("--busca", default="")
    sell = commands.add_parser("vender", help="Registra uma venda e baixa o estoque")
    sell.add_argument("--sku", required=True)
    sell.add_argument("--quantidade", required=True)
    commands.add_parser("resumo", help="Mostra estoque e resultados acumulados")
    export = commands.add_parser("exportar", help="Exporta o estoque para CSV")
    export.add_argument("--arquivo", default="estoque.csv")
    args = parser.parse_args()
    stock = None
    try:
        stock = Estoque(args.db)
        if args.comando == "cadastrar":
            stock.cadastrar(args.sku, args.modelo, args.quantidade, args.custo, args.preco)
            print("Produto cadastrado.")
        elif args.comando == "listar":
            rows = stock.listar(args.busca)
            print(f'{"SKU":24} {"MODELO":32} {"QTD":>6} {"CUSTO":>18} {"PREÇO":>18}')
            for p in rows:
                print(f'{p["sku"]:24} {p["modelo"][:32]:32} {p["quantidade"]:>6} '
                      f'{moeda(p["custo"]):>18} {moeda(p["preco"]):>18}')
            if not rows:
                print("Nenhum produto encontrado.")
        elif args.comando == "vender":
            print("Venda registrada:", moeda(stock.vender(args.sku, args.quantidade)))
        elif args.comando == "resumo":
            for key, value in stock.resumo().items():
                print(f'{key.replace("_", " ").capitalize()}: {value if key == "unidades" else moeda(value)}')
            print("Lucro bruto: receita menos custo dos produtos; não inclui taxas ou despesas.")
        elif args.comando == "exportar":
            stock.exportar(args.arquivo)
            print("CSV salvo em", Path(args.arquivo).resolve())
    except (ValueError, sqlite3.Error, OSError) as exc:
        parser.exit(2, f"Erro: {exc}\n")
    finally:
        if stock is not None:
            stock.fechar()


if __name__ == "__main__":
    main()
