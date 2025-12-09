@echo off
REM Script de compilação da proposta FINEP-Radice
REM Execute este arquivo para gerar o PDF

echo ========================================
echo Compilando proposta_finep_radice.tex
echo ========================================
echo.

REM Verifica se pdflatex está disponível
where pdflatex >nul 2>&1
if %errorlevel% neq 0 (
    echo ERRO: pdflatex nao encontrado!
    echo.
    echo Por favor, instale uma distribuicao LaTeX:
    echo - MiKTeX: https://miktex.org/download
    echo - TeX Live: https://www.tug.org/texlive/
    echo.
    pause
    exit /b 1
)

echo [1/2] Primeira compilacao (gerando referencias)...
pdflatex -interaction=nonstopmode proposta_finep_radice.tex
if %errorlevel% neq 0 (
    echo.
    echo ERRO na primeira compilacao!
    echo Verifique o arquivo proposta_finep_radice.log para detalhes.
    pause
    exit /b 1
)

echo.
echo [2/2] Segunda compilacao (atualizando sumario)...
pdflatex -interaction=nonstopmode proposta_finep_radice.tex
if %errorlevel% neq 0 (
    echo.
    echo ERRO na segunda compilacao!
    echo Verifique o arquivo proposta_finep_radice.log para detalhes.
    pause
    exit /b 1
)

echo.
echo ========================================
echo SUCESSO! PDF gerado com sucesso!
echo ========================================
echo.
echo Arquivo gerado: proposta_finep_radice.pdf
echo.
pause
