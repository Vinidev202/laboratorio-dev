# Sales Insights — Painel de Vendas

**JavaScript · HTML · CSS · Visualização de dados · Sem dependências**

Dashboard demonstrativo de varejo com indicadores calculados no navegador, filtros combináveis, receita por produto e exportação CSV. Interface responsiva em azul profundo e tons claros.

## Funcionalidades

- Receita, lucro bruto, margem bruta e unidades vendidas.
- Filtros de mês, canal e pesquisa de produto, incluindo combinações.
- Distribuição da receita por produto e por canal.
- Tabela de vendas ordenada pela data mais recente.
- Exportação dos registros filtrados em CSV compatível com planilhas.
- Estado vazio explícito e margem de 0% quando não há vendas.

## Executar

Abra **`index.html`** diretamente no navegador ou use um servidor local:

```bash
git clone https://github.com/Vinidev202/laboratorio-dev.git
cd laboratorio-dev/painel-vendas
python3 -m http.server 8000
```

Com o servidor, acesse `http://localhost:8000`. Não é necessário instalar dependências.

## Dados e indicadores

O conjunto inclui **10 registros fictícios** de outubro a dezembro de 2026. Não há dados de clientes nem conexão com empresas. Os preços são exemplos de cálculo, não cotações.

| Indicador | Regra |
| --- | --- |
| Receita | Soma de quantidade × preço unitário. |
| Lucro bruto | Receita menos custo dos produtos vendidos. |
| Margem bruta | Lucro bruto / receita × 100; zero no recorte vazio. |
| Unidades | Soma das quantidades. |

O lucro bruto não inclui taxas, tributos, frete ou despesas operacionais. Dezembro apresenta R$ 14.450 de receita, R$ 2.050 de lucro bruto e 5 unidades em 4 registros.

## Testes

Com Node.js instalado:

```bash
node test.mjs
```

Testes de totalização, filtros combinados, pesquisa sem resultados, margem vazia, agrupamento e proteção do CSV contra fórmulas. Valores monetários são armazenados em centavos inteiros.

## Organização

- `index.html`: interface, estilos, dados demonstrativos e funções de cálculo.
- `test.mjs`: testes sem bibliotecas externas.
- `../LICENSE`: licença MIT do repositório.

Foi escolhido um arquivo de aplicação único para facilitar a demonstração offline. Uma evolução natural é separar módulos, adicionar importação validada de CSV e conectar uma API autenticada.

Projeto de estudo criado para o portfólio de [Vini](https://github.com/Vinidev202) com apoio de IA. Não representa um sistema comercial em produção.
