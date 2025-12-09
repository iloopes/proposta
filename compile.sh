#!/bin/bash
# Script de compilação da proposta FINEP-Radice
# Execute com: bash compile.sh

echo "========================================"
echo "Compilando proposta_finep_radice.tex"
echo "========================================"
echo ""

# Verifica se pdflatex está disponível
if ! command -v pdflatex &> /dev/null; then
    echo "ERRO: pdflatex não encontrado!"
    echo ""
    echo "Por favor, instale uma distribuição LaTeX:"
    echo "- Ubuntu/Debian: sudo apt-get install texlive-full"
    echo "- macOS: brew install --cask mactex"
    echo ""
    exit 1
fi

echo "[1/2] Primeira compilação (gerando referências)..."
pdflatex -interaction=nonstopmode proposta_finep_radice.tex
if [ $? -ne 0 ]; then
    echo ""
    echo "ERRO na primeira compilação!"
    echo "Verifique o arquivo proposta_finep_radice.log para detalhes."
    exit 1
fi

echo ""
echo "[2/2] Segunda compilação (atualizando sumário)..."
pdflatex -interaction=nonstopmode proposta_finep_radice.tex
if [ $? -ne 0 ]; then
    echo ""
    echo "ERRO na segunda compilação!"
    echo "Verifique o arquivo proposta_finep_radice.log para detalhes."
    exit 1
fi

echo ""
echo "========================================"
echo "SUCESSO! PDF gerado com sucesso!"
echo "========================================"
echo ""
echo "Arquivo gerado: proposta_finep_radice.pdf"
echo ""
