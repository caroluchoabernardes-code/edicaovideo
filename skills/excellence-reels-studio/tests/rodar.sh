#!/bin/bash
# Roda todos os testes da skill. Uso: bash tests/rodar.sh
cd "$(dirname "$0")/.." && python3 -W ignore::ResourceWarning -m unittest discover -s tests -v
