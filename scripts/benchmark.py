"""Mede tempo e pico de memória de DuckDB x pandas, um processo por abordagem.
Compara a leitura do mesmo dado em CSV e em Parquet (colunar, comprimido).

Uso: python scripts/benchmark.py [linhas]
No Windows, a medição de memória requer: pip install psutil
"""
import subprocess
import sys
import tempfile
import time
from pathlib import Path

MODOS = ["duckdb", "pandas", "pandas-pyarrow", "duckdb-parquet", "pandas-parquet"]
COLUNAS = ["produto", "categoria", "valor", "qtd", "status"]


def pico_mb():
    if sys.platform == "win32":
        import psutil
        return psutil.Process().memory_info().peak_wset / 1024**2
    import resource
    pico = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    return pico / (1024**2 if sys.platform == "darwin" else 1024)


def gerar(caminho, linhas):
    import duckdb
    duckdb.sql(f"""
        COPY (
            SELECT ['Cadeira','Monitor','Teclado','Webcam','Mesa'][1 + i % 5] AS produto,
                   ['Móveis','Eletrônicos','Acessórios'][1 + i % 3] AS categoria,
                   50 + (i * 7919) % 4950 AS valor,
                   1 + i % 49 AS qtd,
                   CASE WHEN i % 10 < 7 THEN 'Ativo'
                        WHEN i % 10 < 9 THEN 'Cancelado' ELSE 'Pendente' END AS status
            FROM range({linhas}) t(i)
        ) TO '{caminho}' (HEADER)
    """)


def para_parquet(csv, parquet):
    import duckdb
    duckdb.sql(f"COPY (SELECT * FROM '{csv}') TO '{parquet}' (FORMAT PARQUET)")


def medir(modo, caminho):
    import duckdb
    import pandas as pd
    inicio = time.perf_counter()
    if modo.startswith("duckdb"):
        duckdb.sql(f"""SELECT produto, categoria, COUNT(*), SUM(valor * qtd)
                       FROM '{caminho}' WHERE status = 'Ativo' GROUP BY ALL""").df()
    else:
        if modo == "pandas-parquet":
            df = pd.read_parquet(caminho, columns=COLUNAS)
        else:
            opcoes = {"engine": "pyarrow"} if modo == "pandas-pyarrow" else {}
            df = pd.read_csv(caminho, **opcoes)
        (df[df["status"] == "Ativo"]
         .assign(total=lambda x: x["valor"] * x["qtd"])
         .groupby(["produto", "categoria"])["total"].agg(["count", "sum"]))
    print(f"{modo:16} {time.perf_counter() - inicio:6.2f} s   pico {pico_mb():6.0f} MB")


if __name__ == "__main__":
    if len(sys.argv) == 3:  # chamada interna: modo e arquivo
        medir(sys.argv[1], sys.argv[2])
    else:
        linhas = int(sys.argv[1]) if len(sys.argv) > 1 else 500_000
        with tempfile.TemporaryDirectory() as pasta:
            csv = (Path(pasta) / "bench.csv").as_posix()
            parquet = (Path(pasta) / "bench.parquet").as_posix()
            gerar(csv, linhas)
            para_parquet(csv, parquet)
            print(f"{linhas} linhas | CSV {Path(csv).stat().st_size / 1e6:.1f} MB"
                  f" | Parquet {Path(parquet).stat().st_size / 1e6:.1f} MB")
            for modo in MODOS:
                arquivo = parquet if modo.endswith("parquet") else csv
                subprocess.run([sys.executable, __file__, modo, arquivo], check=True)
