# Upgrade Lab — Simulador de Upgrade

**JavaScript · HTML · CSS · Responsivo · Sem dependências**

Aplicação web para explorar cenários de troca de aparelhos: preço do novo produto, crédito pelo usado, entrada adicional e parcelamento. Visual discreto em verde profundo e tons claros, com cálculos atualizados durante a edição.

## Funcionalidades

- Simulação imediata de troca e entrada adicional.
- Parcelamento de até 18 vezes, com ajuste de centavos na última parcela.
- Acréscimo **total** opcional aplicado uma única vez ao saldo.
- Detalhamento do saldo, acréscimo e desembolso em dinheiro.
- Validação de valores negativos, campos vazios e entradas superiores ao preço.
- Layout adaptável a celular, navegação por teclado e resultado anunciado por leitores de tela.

## Experimentar

Baixe o repositório e abra **`index.html`** no navegador. Não há instalação, cadastro, serviços externos ou envio dos valores preenchidos.

```bash
git clone https://github.com/Vinidev202/laboratorio-dev.git
cd laboratorio-dev/simulador-upgrade
# Abra index.html no navegador ou inicie um servidor local:
python3 -m http.server 8000
```

Com o servidor, acesse `http://localhost:8000`.

## Regra de cálculo

```text
Saldo = preço do aparelho − crédito pelo usado − entrada adicional
Acréscimo = saldo × percentual total informado
Total parcelado = saldo + acréscimo
Desembolso em dinheiro = entrada adicional + total parcelado
```

O exemplo inicial usa R$ 4.200 de preço, R$ 1.800 de troca e R$ 600 de entrada: saldo de R$ 1.800, ou 10 parcelas de R$ 180 sem acréscimo. Todos os valores são fictícios.

Os cálculos monetários usam centavos inteiros. O percentual informado **não é taxa mensal, CET nem cálculo de financiamento composto**. A aplicação não avalia automaticamente o aparelho e não representa uma oferta comercial.

## Testes

Com Node.js instalado, execute:

```bash
node test.mjs
```

A suíte cobre o cenário inicial, acréscimo, distribuição de centavos, saldo zero e entradas inválidas.

## Escopo e autoria

Projeto demonstrativo criado para o portfólio de [Vini](https://github.com/Vinidev202) com apoio de IA. Sem integração com estoque, meios de pagamento ou dados de clientes. Não armazena simulações. Licença MIT.
