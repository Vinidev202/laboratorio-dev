# Estoque Inteligente

**Python · SQLite · CLI · Sem dependências externas**

Controle local de produtos e vendas inspirado na rotina do varejo de tecnologia. Um projeto demonstrativo com persistência em SQLite, valores em centavos e operações de venda transacionais.

## O que faz

- Cadastra produtos com SKU, modelo, quantidade, custo e preço.
- Pesquisa por SKU ou modelo e lista o estoque disponível.
- Registra vendas e impede saídas acima da quantidade disponível.
- Calcula faturamento e lucro bruto a partir das vendas registradas.
- Exporta o estoque para CSV com separador `;` e proteção contra fórmulas em descrições.
- Preserva o custo e o preço de cada venda no histórico.

## Executar

Requer **Python 3.10 ou superior**. Não é necessário instalar pacotes.

```bash
git clone https://github.com/Vinidev202/laboratorio-dev.git
cd laboratorio-dev/estoque-inteligente
python3 estoque.py cadastrar --sku IP-01 --modelo "iPhone demonstrativo 128 GB" --quantidade 3 --custo 1800.00 --preco 2190.00
python3 estoque.py listar
python3 estoque.py vender --sku IP-01 --quantidade 1
python3 estoque.py resumo
python3 estoque.py exportar --arquivo estoque.csv
```

No Windows, use `python` ou `py` se `python3` não estiver disponível. O arquivo `estoque.db` é criado na pasta atual. Para escolher outro banco: `python3 estoque.py --db demo.db listar`.

Os valores acima são **fictícios**, apenas para demonstrar o fluxo. Use ponto ou vírgula decimal, sem separadores de milhar.

## Testes

```bash
python3 -m unittest -v
```

Os testes usam bancos temporários e cobrem persistência, cálculo de lucro, venda sem estoque, duplicidade, validação monetária, pesquisa e exportação.

## Decisões técnicas

| Decisão | Motivo |
| --- | --- |
| Valores inteiros em centavos | Evitar erros de ponto flutuante nos cálculos. |
| SQLite e biblioteca padrão | Facilitar a execução local sem infraestrutura. |
| Venda em uma transação | Manter a baixa do estoque e o registro da venda consistentes. |
| Consultas parametrizadas | Separar dados do usuário das instruções SQL. |

## Escopo

Protótipo de estudo para uso local, sem autenticação, emissão fiscal, reposição, devoluções ou interface gráfica. O lucro é **bruto**: não desconta taxas, tributos ou despesas. Faça cópias do banco caso utilize dados próprios.

Criado para o portfólio de [Vini](https://github.com/Vinidev202) com apoio de IA. Código disponibilizado sob a licença MIT.
