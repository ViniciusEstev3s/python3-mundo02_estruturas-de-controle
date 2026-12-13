<div align="center">

# 🐍 Python 3 — Mundo 2
**Curso em Vídeo & Estudonauta**

![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)
![Status](https://img.shields.io/badge/Status-Concluído-4CAF50?style=for-the-badge)
![Carga Horária](https://img.shields.io/badge/Carga_Horária-40h-FF9800?style=for-the-badge&logo=clockify&logoColor=white)
![Plataforma](https://img.shields.io/badge/Curso_em_Vídeo-Estudonauta-151515?style=for-the-badge&logo=youtube&logoColor=red)
![Licença](https://img.shields.io/badge/Licença-MIT-1081c2?style=for-the-badge)

---
*Repositório contendo a resolução prática e documentada dos **36 exercícios** propostos no módulo **Mundo 2 — Estruturas de Controle** do curso de Python 3, ministrado pelo professor **Gustavo Guanabara**.*
</div>

<br>

## 📚 Sobre o Módulo 2

O **Mundo 2** dá continuidade ao [Mundo 1](https://github.com/ViniciusEstev3s/python3-mundo01_fundamentos) e aprofunda o **controle de fluxo** em Python. O foco sai das instruções sequenciais e passa para programas que tomam decisões em vários níveis e repetem tarefas: validação de dados, contadores, acumuladores, menus interativos, jogos e sequências matemáticas.

🔗 **Página do curso:** [Python 3 — Mundo 02: Estruturas de Controle](https://www.estudonauta.com/curso/python-3-mundo-02-estruturas-de-controle/)

### 🎯 Tópicos Abordados por Fases:
* **Fase 12 — Condições Aninhadas:** Estruturas `if`, `elif` e `else` encadeadas, múltiplos caminhos de decisão e combinação de operadores lógicos.
* **Fase 13 — Estrutura de Repetição `for`:** Laços com `range()` (início, fim e passo), contagens crescentes e decrescentes, somatórios e iteração sobre strings.
* **Fase 14 — Estrutura de Repetição `while`:** Laços com condição de parada, validação de entradas, menus de opções e repetições de quantidade indefinida.
* **Fase 15 — Interrompendo Repetições:** Laço infinito `while True` com `break`, uso de *flags* (valores de parada) e controle refinado do fluxo de execução.

---

## 🗂️ Lista Detalhada de Exercícios (036 a 071)

| Desafio | Título do Exercício | Descrição do Problema | Funções & Recursos Principais |
| :---: | :--- | :--- | :--- |
| **036** | Aprovando Empréstimo | Aprovar ou negar um financiamento de casa com base no salário e na prestação (máx. 30% da renda). | `if/else`, cálculo de porcentagem |
| **037** | Conversor de Bases Numéricas | Converter um número inteiro para binário, octal ou hexadecimal, à escolha do usuário. | `bin()`, `oct()`, `hex()`, `elif` |
| **038** | Comparando números | Ler dois números e informar qual é o maior ou se são iguais. | `if/elif/else` |
| **039** | Alistamento Militar | Informar, pelo ano de nascimento, se o jovem ainda vai se alistar, deve se alistar ou já passou do prazo. | `datetime.date.today()`, `elif` |
| **040** | Aquele clássico da Média | Calcular a média de duas notas e classificar o aluno como reprovado, em recuperação ou aprovado. | Condições aninhadas |
| **041** | Classificando Atletas | Classificar um atleta na categoria correta (Mirim, Infantil, Júnior, Sênior ou Master) pela idade. | `elif` com faixas de valores |
| **042** | Analisando Triângulos v2.0 | Verificar se três retas formam um triângulo e classificá-lo como equilátero, isósceles ou escaleno. | Desigualdade triangular, `and`/`or` |
| **043** | Índice de Massa Corporal | Calcular o IMC a partir de peso e altura e exibir a classificação correspondente. | Operador `**`, faixas com `elif` |
| **044** | Gerenciador de Pagamentos | Calcular o valor final de um produto conforme a forma de pagamento (à vista, cartão, parcelado). | Menu de opções, descontos e juros |
| **045** | GAME: Pedra, Papel e Tesoura | Jogar Jokenpô contra o computador, com sorteio da jogada e definição do vencedor. | `random.randint()`, `time.sleep()` |
| **046** | Contagem regressiva | Exibir uma contagem regressiva de 10 a 0 com pausa de 1 segundo entre os números. | `for`, `range()` com passo negativo, `sleep()` |
| **047** | Contagem de pares | Exibir todos os números pares no intervalo de 1 a 50. | `range()` com passo |
| **048** | Soma ímpares múltiplos de três | Somar os números ímpares e múltiplos de 3 entre 1 e 500. | Acumulador, operador `%` |
| **049** | Tabuada v2.0 | Refazer a tabuada do desafio 009 utilizando um laço de repetição. | `for`, `range(1, 11)` |
| **050** | Soma dos pares | Ler seis números inteiros e somar apenas os pares. | Acumulador e contador |
| **051** | Progressão Aritmética | Exibir os 10 primeiros termos de uma PA a partir do primeiro termo e da razão. | `range()` com passo variável |
| **052** | Números primos | Verificar se um número inteiro é primo contando seus divisores. | Contador de divisores, `%` |
| **053** | Detector de Palíndromo | Verificar se uma frase é um palíndromo, ignorando os espaços. | `.split()`, `.join()`, fatiamento `[::-1]` |
| **054** | Grupo da Maioridade | Ler o ano de nascimento de sete pessoas e contar quantas são maiores e menores de idade. | `for`, `datetime`, contadores |
| **055** | Maior e menor da sequência | Ler o peso de cinco pessoas e mostrar o maior e o menor valor. | Comparação dentro do laço |
| **056** | Analisador completo | Ler nome, idade e sexo de quatro pessoas e exibir média de idade, homem mais velho e mulheres com menos de 20 anos. | Acumuladores e condicionais no laço |
| **057** | Validação de Dados | Ler o sexo de uma pessoa aceitando apenas `M` ou `F`, repetindo a pergunta em caso de erro. | `while`, `.strip().upper()[0]` |
| **058** | Jogo da Adivinhação v2.0 | Melhorar o desafio 028: o jogador tenta até acertar e o programa mostra o número de palpites. | `while`, `random.randint()`, contador |
| **059** | Criando um Menu de Opções | Ler dois valores e exibir um menu para somar, multiplicar, mostrar o maior, trocar os números ou sair. | `while`, menu interativo |
| **060** | Cálculo do Fatorial | Calcular e exibir o fatorial de um número, mostrando cada etapa da multiplicação. | `while`, `math.factorial()` |
| **061** | Progressão Aritmética v2.0 | Refazer o desafio 051 gerando os 10 primeiros termos da PA com `while`. | `while`, contador |
| **062** | Super Progressão Aritmética v3.0 | Exibir os 10 primeiros termos da PA e perguntar quantos termos a mais o usuário deseja ver. | `while` aninhado, acumulador |
| **063** | Sequência de Fibonacci v1.0 | Exibir os *n* primeiros termos da sequência de Fibonacci. | `while`, troca de variáveis |
| **064** | Tratando vários valores v1.0 | Ler vários números até que o valor de parada 999 seja digitado e mostrar a quantidade e a soma. | *Flag* de parada, `while` |
| **065** | Maior e Menor valores | Ler vários números, mostrar a média, o maior e o menor, perguntando se o usuário quer continuar. | `while`, controle de continuação |
| **066** | Vários números com flag | Ler números até que 999 seja digitado e mostrar quantos foram lidos e a soma (sem a *flag*). | `while True`, `break` |
| **067** | Tabuada v3.0 | Exibir a tabuada de vários números, um por vez, encerrando quando um valor negativo for digitado. | `while True`, `break`, `for` |
| **068** | Jogo do Par ou Ímpar | Jogar par ou ímpar contra o computador até perder, exibindo o total de vitórias consecutivas. | `while True`, `random`, `break` |
| **069** | Análise de dados do grupo | Cadastrar pessoas e contar maiores de 18 anos, homens e mulheres com menos de 20 anos. | Validação com `while`, contadores |
| **070** | Estatísticas em produtos | Ler nome e preço de vários produtos e exibir total gasto, itens acima de R$1000 e o produto mais barato. | Acumuladores, `break` |
| **071** | Simulador de Caixa Eletrônico | Calcular a menor quantidade de cédulas (R$50, R$20, R$10 e R$1) para entregar um valor de saque. | `while True`, divisão inteira `//`, `%` |

---

## 🚀 Como Executar os Projetos

### Pré-requisitos
* **Python 3.8+** instalado no ambiente de desenvolvimento.
* Nenhuma biblioteca externa é necessária: todos os exercícios usam apenas a biblioteca padrão (`random`, `time`, `datetime`, `math`).

### 1. Clonar o repositório
```bash
git clone https://github.com/ViniciusEstev3s/python3-mundo02_estruturas-de-controle
cd python3-mundo02_estruturas-de-controle
```

### 2. Executar um exercício
```bash
python desafio036.py
```

---

### 👨‍💻 Autor
Desenvolvido por **Vinícius Esteves**.
