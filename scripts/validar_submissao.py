"""Confere o formato dos CSVs antes de gastar um envio no Kaggle (só biblioteca padrão)."""
import csv
import sys
from pathlib import Path

IDS_TESTE = [str(i) for i in range(892, 1310)]  # 418 passageiros do test.csv


def erros(caminho):
    with open(caminho, newline="") as arquivo:
        linhas = list(csv.reader(arquivo))
    if not linhas or linhas[0] != ["PassengerId", "Survived"]:
        return ["cabeçalho deve ser PassengerId,Survived"]
    dados = linhas[1:]
    if any(len(l) != 2 for l in dados):
        return ["há linha sem exatamente 2 colunas"]
    achados = []
    if sorted(l[0] for l in dados) != sorted(IDS_TESTE):
        achados.append(f"PassengerId deve ser 892 a 1309, sem repetir (há {len(dados)} linhas)")
    if any(l[1] not in ("0", "1") for l in dados):
        achados.append("Survived deve ser 0 ou 1 (inteiro)")
    return achados


def main(argumentos):
    pasta = Path(__file__).resolve().parent.parent / "submissions"
    arquivos = [Path(a) for a in argumentos] or sorted(pasta.glob("*.csv"))
    if not arquivos:
        print("Nenhum CSV para validar.")
        return 0
    falhou = False
    for caminho in arquivos:
        achados = erros(caminho)
        falhou = falhou or bool(achados)
        print(f"{'ERRO' if achados else 'OK  '} {caminho.name} {'; '.join(achados)}")
    return int(falhou)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
