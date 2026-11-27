# Agrupamento de Notícias com K-Means e Hadoop

## Sobre o projeto

Este projeto apresenta a execução do algoritmo K-Means para agrupamento de notícias textuais, utilizando a base de dados Reuters C50.

A atividade teve como objetivo aplicar técnicas de mineração de dados e processamento distribuído para identificar grupos de notícias com características semelhantes.

## Objetivos

- Executar o algoritmo K-Means sobre documentos textuais.
- Utilizar o Hadoop para gerenciamento e processamento dos dados.
- Aplicar técnicas de transformação de textos em vetores.
- Analisar os agrupamentos gerados pelo algoritmo.

## Tecnologias utilizadas

- Python 3
- Apache Hadoop
- Apache Mahout 0.13.0
- K-Means
- Base de dados Reuters C50
- Ubuntu / WSL

## Estrutura do projeto

```text
kmeans-hadoop-analise-noticias/
├── kmeans_reuters.py
├── README.md
├── resultados/
│   ├── resultados_kmeans.csv
│   ├── seq2sparse.log
│   └── yarn.log
├── relatorio/
└── imagens/
```

## Procedimentos realizados

1. Preparação da base de dados Reuters C50.
2. Configuração do ambiente Hadoop.
3. Organização dos arquivos no HDFS.
4. Conversão dos documentos textuais para representação vetorial.
5. Execução do algoritmo K-Means.
6. Exportação dos resultados para análise.

## Resultados

A execução gerou dois agrupamentos principais:

| Cluster | Quantidade de notícias |
|---|---:|
| 0 | 1430 |
| 1 | 74 |
| **Total** | **1504** |

Os resultados foram exportados para um arquivo CSV, permitindo consultar a distribuição dos documentos entre os clusters.

## Análise

A distribuição demonstra que os agrupamentos possuem tamanhos diferentes. Essa característica indica que o algoritmo identificou grupos com concentrações distintas de documentos.

A avaliação da relação temática entre as notícias deve considerar também o conteúdo dos documentos associados a cada cluster.

## Arquivos

- `kmeans_reuters.py`: código utilizado na atividade.
- `resultados/resultados_kmeans.csv`: resultados do agrupamento.
- `resultados/`: registros de execução e processamento.
- `relatorio/`: documentação acadêmica.
- `imagens/`: capturas de tela das etapas realizadas.

## Autor

Projeto desenvolvido como atividade acadêmica na área de Inteligência Artificial e Mineração de Dados.
