# Como Compilar a Proposta FINEP-Radice

## ⚠️ IMPORTANTE: Antes de Compilar

O documento referencia o arquivo `Fluxograma_IA_ENGIE.pdf` que precisa ser criado a partir da imagem do fluxograma fornecida.

### Opção 1: Adicionar o Fluxograma
1. Salve o fluxograma como `Fluxograma_IA_ENGIE.pdf` neste diretório
2. Compile normalmente

### Opção 2: Remover Temporariamente a Referência
Se você não tem o fluxograma ainda, comente as linhas 105-110 no arquivo `proposta_finep_radice.tex`:

```latex
% \begin{figure}[H]
% \centering
% \includegraphics[width=0.95\textwidth]{Fluxograma_IA_ENGIE.pdf}
% \caption{Fluxograma do algoritmo de predição de falhas em buchas capacitivas desenvolvido no P\&D ENGIE}
% \label{fig:fluxograma_ia}
% \end{figure}
```

## 🖥️ Compilação no Windows

### Pré-requisitos
Instale uma distribuição LaTeX:
- **MiKTeX** (recomendado): https://miktex.org/download
- **TeX Live**: https://www.tug.org/texlive/

### Compilar
1. Clique duas vezes em `compile.bat`
2. Ou abra o terminal e execute:
   ```cmd
   compile.bat
   ```

### Compilação Manual
```cmd
pdflatex proposta_finep_radice.tex
pdflatex proposta_finep_radice.tex
```
(Execute 2 vezes para gerar o sumário corretamente)

## 🐧 Compilação no Linux/Mac

### Pré-requisitos

**Ubuntu/Debian:**
```bash
sudo apt-get install texlive-full
```

**macOS:**
```bash
brew install --cask mactex
```

### Compilar
```bash
bash compile.sh
```

### Compilação Manual
```bash
pdflatex proposta_finep_radice.tex
pdflatex proposta_finep_radice.tex
```

## 🚀 Usando Overleaf (Online)

Se você não quiser instalar LaTeX localmente:

1. Acesse https://www.overleaf.com
2. Crie um novo projeto (New Project → Upload Project)
3. Faça upload de todo o diretório `finep-radice`
4. Clique em "Recompile" para gerar o PDF

## 📦 Pacotes LaTeX Necessários

O documento usa os seguintes pacotes:
- `inputenc`, `fontenc` - Codificação portuguesa
- `geometry` - Layout da página
- `graphicx` - Imagens
- `tabularx`, `booktabs` - Tabelas profissionais
- `xcolor` - Cores
- `tcolorbox` - Caixas destacadas
- `tikz` - Diagrama de Venn
- `hyperref` - Links no PDF
- `fancyhdr` - Cabeçalhos/rodapés
- `titlesec` - Formatação de títulos

A maioria das distribuições LaTeX já vem com esses pacotes. Se faltar algum, o MiKTeX instalará automaticamente.

## ❗ Solução de Problemas

### Erro: "File 'Fluxograma_IA_ENGIE.pdf' not found"
- Adicione o arquivo do fluxograma no diretório
- Ou comente a figura (linhas 105-110)

### Erro: "Package tikz not found"
- Instale o pacote: `tlmgr install pgf` (TeX Live)
- Ou reinstale com distribuição completa

### Erro: "Undefined control sequence"
- Verifique se todos os pacotes estão instalados
- Use `texlive-full` em vez de `texlive-base`

### PDF não atualiza sumário
- Compile 2 vezes (é necessário!)
- Ou use `latexmk -pdf proposta_finep_radice.tex`

## 📄 Arquivos Gerados

Após compilação bem-sucedida:
- ✅ `proposta_finep_radice.pdf` - **Arquivo final**
- `proposta_finep_radice.aux` - Arquivo auxiliar
- `proposta_finep_radice.log` - Log de compilação
- `proposta_finep_radice.toc` - Table of Contents
- `proposta_finep_radice.out` - Hyperlinks

Você pode deletar os arquivos auxiliares (.aux, .log, .toc, .out) sem problemas.

## 🧹 Limpar Arquivos Auxiliares

**Windows:**
```cmd
del *.aux *.log *.toc *.out
```

**Linux/Mac:**
```bash
rm -f *.aux *.log *.toc *.out
```

Ou use latexmk:
```bash
latexmk -c
```
