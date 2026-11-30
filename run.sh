#!/usr/bin/env bash
# Uso: ./run.sh build | lab | exec | check | shell
cd "$(dirname "$0")" || exit 1
IMAGEM=titanic-ml
D=(docker run --rm -v "$PWD:/workspace")

case "$1" in
  build) docker build -t "$IMAGEM" . ;;
  lab)   "${D[@]}" -p 127.0.0.1:8888:8888 "$IMAGEM" jupyter lab --ip 0.0.0.0 --no-browser --allow-root \
           --IdentityProvider.token='' ;;  # sem senha: a porta só abre neste computador
  exec)  "${D[@]}" "$IMAGEM" bash -c 'for n in notebooks/titanic_pca_lda.ipynb notebooks/titanic.ipynb; do jupyter nbconvert --to notebook --execute \
           --inplace --ExecutePreprocessor.timeout=1800 "$n" || exit 1; done' ;;
  check) python3 scripts/validar_submissao.py "${@:2}" ;;
  shell) "${D[@]}" -it "$IMAGEM" bash ;;
  *) echo "uso: ./run.sh build | lab | exec | check | shell"; exit 1 ;;
esac
