# Job Shop Scheduling Sandbox

Implementação em Python de algoritmos para resolução do **Job Shop Scheduling Problem (JSSP)**, um problema clássico de otimização combinatória.

O projeto implementa três algoritmos para encontrar programações que minimizem o *makespan* (tempo total necessário para concluir todos os trabalhos):

- **Tabu Search**
- **Beam Search**
- **Ant Colony Optimization (ACO)**

## Funcionalidades

- Leitura de instâncias JSSP a partir de strings.
- Seleção do algoritmo de otimização.
- Identificação e armazenamento da melhor solução global.
- Cálculo de estatísticas de desempenho.
- Geração de diagramas de Gantt.

## Estrutura do projeto

```text
job-shop-scheduling/
│
├── algorithms/
│   ├── __init__.py
│   ├── tabu_search.py
│   ├── beam_search.py
│   └── ant_colony_optimization.py
│
├── utils/
│   ├── __init__.py
│   ├── parser.py
│   └── visualization.py
│
├── job_shop_scheduling.py
├── main.py
├── requirements.txt
└── .gitignore
```

## Tecnologias utilizadas

- Python 3
- NumPy
- Pandas
- Matplotlib

## Instalação de dependências

Use [requirements.txt](requirements.txt) para instalar as dependências do projeto:
```bash
pip install -r requirements.txt
```

## Execução

Com as dependências devidamente instaladas, execute o programa a partir da raíz do projeto:
```bash
python3 main.py
```
O programa irá solicitar a escolha do algoritmo e a instância registrada será executada 10 vezes.

A instância e os parâmetros podem ser modificados diretamente em [main.py](main.py).

## Resultados

Ao final das execuções, o programa apresenta estatísticas relacionadas às soluções encontradas.
Entre as informações disponibilizadas estão:
- Melhor makespan encontrado
- Makespan médio das execuções
- Desvio padrão dos resultados
- Sequência de operações da melhor solução

É gerada na raíz do projeto, para cada execução, uma imagem com um diagrama de Gantt, permitindo visualizar a distribuição das operações ao longo do tempo e a utilização de cada máquina.