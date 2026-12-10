# Laboratório de desenvolvimento

**Projetos pessoais de estudo por Vini.**

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white) ![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=flat-square&logo=javascript&logoColor=black) ![SQLite](https://img.shields.io/badge/SQLite-003B57?style=flat-square&logo=sqlite&logoColor=white) ![MIT](https://img.shields.io/badge/Licença-MIT-34524A?style=flat-square)

Três aplicações pequenas para explorar programação, interfaces e dados. Cada pasta contém o código, um guia de execução e testes das regras principais.

## Explore os projetos

| Projeto | Funcionalidades | Tecnologias |
| --- | --- | --- |
| [Estoque Inteligente](estoque-inteligente/) | Cadastro, pesquisa, venda com baixa de estoque, relatório e CSV. | Python · SQLite |
| [Upgrade Lab](simulador-upgrade/) | Simulação de troca, entrada, acréscimo total e parcelas. | HTML · CSS · JavaScript |
| [Sales Insights](painel-vendas/) | Indicadores, filtros por mês e canal, gráficos e exportação CSV. | HTML · CSS · JavaScript |

## Começar

```bash
git clone https://github.com/Vinidev202/laboratorio-dev.git
cd laboratorio-dev
```

**Aplicações web:** abra `simulador-upgrade/index.html` ou `painel-vendas/index.html` no navegador. Elas funcionam localmente, sem instalar pacotes. Se preferir um servidor local:

```bash
python3 -m http.server 8000
```

Acesse `http://localhost:8000/simulador-upgrade/` ou `http://localhost:8000/painel-vendas/`.

**Estoque:** requer Python 3.10 ou superior. O guia da pasta mostra o fluxo completo de cadastro e venda.

```bash
python3 estoque-inteligente/estoque.py --help
```

## Testes das regras de negócio

```bash
python3 -m unittest discover -s estoque-inteligente -v
node simulador-upgrade/test.mjs
node painel-vendas/test.mjs
```

Os testes JavaScript requerem Node.js; os programas web funcionam sem ele. As verificações cobrem estoque insuficiente, persistência, valores monetários, distribuição de centavos, filtros e exportação. Os dados dos exemplos são fictícios.

## Decisões e escopo

- Valores monetários em centavos inteiros.
- SQLite e biblioteca padrão no projeto Python.
- HTML, CSS e JavaScript sem dependências nas demonstrações web.
- Protótipos educacionais desenvolvidos com apoio de IA, sem dados de clientes ou integração com empresas.
- Limitações e possibilidades de evolução descritas no README de cada projeto.

[Licença MIT](LICENSE) · [Perfil de Vini](https://github.com/Vinidev202)
