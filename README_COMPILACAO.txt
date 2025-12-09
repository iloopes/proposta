================================================================================
  GUIA RÁPIDO - COMPILAÇÃO DA PROPOSTA FINEP-RADICE
================================================================================

📌 OPÇÃO 1: COMPILAR LOCALMENTE (WINDOWS)
------------------------------------------
1. Instale MiKTeX: https://miktex.org/download
2. Clique duas vezes em: compile.bat
3. Aguarde a compilação (pode demorar na primeira vez)
4. PDF gerado: proposta_finep_radice.pdf

📌 OPÇÃO 2: USAR OVERLEAF (ONLINE - MAIS FÁCIL)
------------------------------------------------
1. Acesse: https://www.overleaf.com
2. Crie conta gratuita (se não tiver)
3. Novo Projeto → Upload Project
4. Faça upload de TODA a pasta finep-radice
5. Clique em "Recompile"
6. Download do PDF pronto!

📌 OPÇÃO 3: COMPILAÇÃO MANUAL
------------------------------
Abra o terminal (CMD) nesta pasta e execute:

    pdflatex proposta_finep_radice.tex
    pdflatex proposta_finep_radice.tex

(Sim, duas vezes para gerar o sumário!)

================================================================================
⚠️ OBSERVAÇÃO IMPORTANTE
================================================================================

O fluxograma do P&D ENGIE está comentado temporariamente no documento.

Para adicionar o fluxograma:
1. Salve o fluxograma como: Fluxograma_IA_ENGIE.pdf
2. Coloque nesta pasta
3. Descomente as linhas 121-126 em proposta_finep_radice.tex
4. Recompile

================================================================================
📁 ARQUIVOS IMPORTANTES
================================================================================

✅ proposta_finep_radice.tex  - Documento principal (ESTE É O ARQUIVO!)
✅ compile.bat                 - Script de compilação Windows
✅ compile.sh                  - Script de compilação Linux/Mac
✅ COMO_COMPILAR.md           - Guia detalhado
✅ lib/                        - Template e macros LaTeX
✅ arquitetura.jpg             - Diagrama de arquitetura
✅ logo_genesis.png            - Logo da empresa

================================================================================
❓ PROBLEMAS?
================================================================================

1. "pdflatex não encontrado"
   → Instale MiKTeX ou use Overleaf online

2. "File not found: Fluxograma_IA_ENGIE.pdf"
   → Normal! O fluxograma está comentado. Compile mesmo assim.

3. "Package tikz not found"
   → Use MiKTeX (instala automaticamente) ou Overleaf

4. Sumário não aparece
   → Compile 2 vezes!

================================================================================
🎯 RECOMENDAÇÃO
================================================================================

Use o OVERLEAF (opção 2) - é mais fácil e não precisa instalar nada!

https://www.overleaf.com

Basta fazer upload da pasta e clicar em Recompile.

================================================================================
