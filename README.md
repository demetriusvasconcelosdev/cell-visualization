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
