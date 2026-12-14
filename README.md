# Devora Business OS · Demonstração de QA

Como um teste de preço pode passar mesmo quando alguém troca uma divisão por uma multiplicação na documentação?

Na primeira versão do verificador da Devora, o teste refazia a conta sem conferir a fórmula escrita nas instruções do assistente. O resultado continuava correto mesmo com uma regra errada. Este recorte reproduz o problema com dados fictícios e mostra uma forma de detectá-lo.

## Execute em Python 3.12

Somente a biblioteca padrão é necessária. Na raiz do projeto, execute

```bash
python3 preco.py
python3 -m unittest -v
```

O exemplo imprime **R$ 20,00**. Dos R$ 20,00, a taxa de 15% consome R$ 3,00 e a margem de 25% corresponde a R$ 5,00. Restam R$ 12,00 para cobrir o custo simulado.

## Reproduza a falha

1. Em [regra.md](regra.md), troque a divisão por multiplicação na linha do preço.
2. Rode `python3 preco.py`. O programa deve rejeitar a fórmula antes de calcular.
3. Desfaça a troca e rode os testes. Os seis métodos devem passar.

[Os testes](test_preco.py) também fazem cinco alterações em memória, incluindo a remoção e a duplicação da fórmula. Nenhuma delas modifica o arquivo em disco. Os resultados numéricos esperados foram definidos separadamente do cálculo.

## Limites

[O verificador](preco.py) compara literalmente a linha iniciada por “Preço” com uma referência fixa. Mudanças de formatação podem exigir revisão. Ele não interpreta o restante do texto nem testa as respostas de um modelo de IA. O arredondamento para centavos é ilustrativo.

Este projeto de portfólio tem histórico independente. Não inclui registros operacionais, dados de clientes ou o pacote interno da Devora. O fluxo de GitHub Actions está configurado para executar os testes em pushes e pull requests.
