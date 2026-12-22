# Visualização de Grupos Celulares por Expressão Gênica

Compare 2D and 3D t-SNE projections colored by cell type.

## Run locally

Use Python 3.12 in a virtual environment.

```sh
python -m pip install -r requirements.txt
python analyze.py
python analyze.py path/to/data.csv
```

The default run uses a reproducible demo dataset. Pass a CSV to replace it. Provide numeric measurements and cell_type labels.

Results are written to `output/`. Synthetic examples illustrate the technique only. Do not use demo results to make real-world decisions.

## Project structure

The CLI supplies input data, chart rendering and the output directory. The analysis workflow uses a separate domain contract to validate records before generating artifacts.

## Verification

Run `python -m unittest discover -s tests` and `python analyze.py` from the repository root.

<!-- fluxo -->
## Análise com dados de demonstração

A projeção t-SNE transforma 15 medidas de cada amostra em duas ou três coordenadas. Compare as cores dos tipos celulares nas duas vistas.

Execute `python analyze.py` sem argumentos para usar a amostra incluída ou gerada pelo projeto. A execução produz `output/projection-2.png` e `output/projection-3.png` e grava o resumo em `output/summary.csv`.

**1. Projeção em duas dimensões**

![Projeção em duas dimensões](docs/fluxo/1.png)

**2. Projeção em três dimensões**

![Projeção em três dimensões](docs/fluxo/2.png)
<!-- /fluxo -->
