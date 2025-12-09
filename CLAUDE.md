# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a LaTeX-based commercial proposal repository for Genesis Data Culture's FINEP-Radice project. The proposal covers a predictive and prescriptive maintenance system for capacitive bushings using Physics-Informed Machine Learning and advanced AI techniques.

**Key Files:**
- `proposta_finep_radice.tex` - Main proposal document
- `orcamento.xlsx` - Budget spreadsheet with 6 epics (2,710 hours, R$ 474,250.00)
- `arquitetura.jpg` - System architecture diagram
- `lib/utc-report-template.sty` - Genesis custom LaTeX template
- `lib/frontpage_genesis.tex` - Custom cover page
- `lib/macro.tex` - Custom LaTeX macros

## Building the Document

### Compilation Commands

```bash
# Standard compilation (run twice to generate table of contents correctly)
pdflatex proposta_finep_radice.tex
pdflatex proposta_finep_radice.tex

# Using latexmk (recommended - handles multiple passes automatically)
latexmk -pdf proposta_finep_radice.tex

# Clean auxiliary files
latexmk -c

# Clean all generated files including PDF
latexmk -C
```

**Important:** Always compile twice or use `latexmk` to ensure the table of contents and cross-references are correctly generated.

## LaTeX Document Architecture

### Template Structure

The document uses a custom Genesis template with the following hierarchy:

```latex
\documentclass[12pt,a4paper]{article}
\usepackage{lib/utc-report-template}  % Genesis template with colors and styling
\input{lib/macro}                      % Custom macros (boxTEXTE, boxIMAGE, boxVide)

\begin{document}
\input{lib/frontpage_genesis}         % Custom cover page with Genesis branding
\tableofcontents                       % Auto-generated table of contents
% ... document content ...
\end{document}
```

### Genesis Color Palette

The template defines these brand colors (in `lib/utc-report-template.sty:28-33`):

```latex
\definecolor{genesis-red}{RGB}{184,25,24}      % Primary brand color
\definecolor{genesis-dark}{RGB}{9,25,38}       % Dark text
\definecolor{genesis-gray}{RGB}{108,117,125}   % Secondary text
\definecolor{genesis-light}{RGB}{248,249,250}  % Light backgrounds
\definecolor{genesis-accent}{RGB}{23,162,184}  % Accent color (blue)
```

Use these colors with `\textcolor{genesis-red}{Your text}` for consistent branding.

### Custom Environments

The template provides three styled boxes for highlighting content:

```latex
% Information box (blue accent)
\begin{infobox}
Important information
\end{infobox}

% Warning box (orange)
\begin{warningbox}
Attention points or caveats
\end{warningbox}

% Critical information box (red)
\begin{importantbox}
Critical constraints or requirements
\end{importantbox}
```

### Custom Macros (from `lib/macro.tex`)

```latex
% Text box with title
\boxTEXTE{Title}{Content}

% Image box with caption
\boxIMAGE{Box width}{Image width}{Image path}{Caption}{Label}

% Empty styled box
\boxVide{Content}
```

### Professional Tables

Use `booktabs` for clean, professional tables:

```latex
\begin{table}[H]
\centering
\begin{tabularx}{\textwidth}{lXrr}
\toprule
\textbf{Épico} & \textbf{Descrição} & \textbf{HH} & \textbf{Valor} \\
\midrule
1 & Visualizações e Telas & 380 & R\$ 66.500 \\
\bottomrule
\end{tabularx}
\caption{Table caption}
\label{tab:my_table}
\end{table}
```

**Note:** Use `\textbf{}` for bold headers, `\toprule`, `\midrule`, `\bottomrule` (never `\hline`).

### Images and Figures

```latex
\begin{figure}[H]
\centering
\includegraphics[width=\textwidth]{arquitetura.jpg}
\caption{System Architecture}
\label{fig:arquitetura}
\end{figure}

% Reference it with:
As shown in Figure~\ref{fig:arquitetura}...
```

## Project-Specific Data

### Budget Summary (from `orcamento.xlsx`)

- **Total Hours:** 2,710 HH
- **Total Investment:** R$ 474,250.00
- **Hourly Rate:** R$ 175/HH
- **Client:** Radice
- **Project:** FINEP - Predictive Maintenance System for Capacitive Bushings

### Six Epics Breakdown

| Epic | Description | Hours | Value (R$) | % |
|------|-------------|-------|------------|---|
| 1 | Visualizations (React) | 380 | 66,500 | 14.0% |
| 2 | Data Pipeline | 620 | 108,500 | 22.9% |
| 3 | Predictive Models | 1,100 | 192,500 | 40.6% |
| 4 | Prescriptive Maintenance | 150 | 26,250 | 5.5% |
| 5 | Module Integration | 120 | 21,000 | 4.4% |
| 6 | Documentation | 180 | 31,500 | 6.6% |

**Epic 3 is the largest** (40.6% of budget) and includes Physics-Informed ML, Transfer Learning, explainability, and model deployment.

### Key Technical Components (from `arquitetura.jpg`)

The proposed system architecture includes:

1. **Data Layer:** Sensors → Data Quality → Data Lake
2. **Predictive Modeling:** Transfer Learning, Physics-Informed AI
3. **Digital Twin:** Virtual equipment representation (excluded from Epic 1 budget)
4. **Prescriptive Modeling:** Multi-criteria optimization, Pareto frontiers
5. **Visualization Module:** React dashboards
6. **Maintenance Module:** Operational integration

### Critical Project Assumptions

**Inclusions:**
- Reliability study (FMEA, HAZOP) already completed by client
- Access to ENGIE and other utility company data
- Synthetic data generation if needed
- Focus on single relevant failure mode

**Explicit Exclusions:**
- Digital twin NOT included in front-end budget
- Corporate system integrations (e.g., SAP) NOT included
- Software documentation, user manuals, scientific articles NOT included in documentation epic
- Multiple failure modes NOT included (only 1)

### Timeline

- **Execution:** 3 months
- **Technical Reserve:** 1 month
- **Total:** 4 months
- **Proposal Validity:** 30 days

## Writing Style Guidelines

When editing or creating proposal content:

### Tone and Voice
- **Tone:** Professional, technically sound yet accessible
- **Voice:** First person plural (we, our)
- **Style:** Direct, objective, value-oriented
- **Technical Language:** Use when necessary, but avoid excessive jargon

### Key Principles
1. **Client Value Focus:** Always connect technical features to business benefits
2. **Clarity:** Avoid ambiguity, be specific
3. **Confidence:** Demonstrate technical expertise and experience
4. **Honesty:** Be clear about assumptions and scope exclusions

### Vocabulary Preferences
- **Prefer:** solução (solution), sistema (system), abordagem (approach), metodologia (methodology), entregável (deliverable)
- **Avoid:** produto (product), ferramenta (tool - too generic), app

### Formatting Best Practices
- Use **bold** to highlight key points
- Use lists for easy scanning
- Keep paragraphs short (max 4-5 lines)
- Use tables for structured information (epics, costs)

## Quality Checklist

Before finalizing any proposal changes:

- [ ] All budget values are correct and sum to R$ 474,250
- [ ] Client "Radice" and project "FINEP" mentioned correctly
- [ ] Architecture diagram referenced and included
- [ ] Assumptions and exclusions clearly listed
- [ ] Timeline of 3+1 months specified
- [ ] Proposal validity (30 days) included
- [ ] Professional and technical tone maintained
- [ ] All sections numbered correctly
- [ ] Table of contents generated correctly (compile 2x)
- [ ] Genesis logo included on cover
- [ ] No LaTeX compilation errors
- [ ] Formatting consistent with Genesis template

## Common Development Tasks

### View Compilation Output
```bash
# Check for LaTeX errors in log file
grep -i error proposta_finep_radice.log

# Check for warnings
grep -i warning proposta_finep_radice.log
```

### Test Changes
```bash
# Quick compile and check
pdflatex proposta_finep_radice.tex && grep -i "error\|warning" proposta_finep_radice.log
```

### Working with Budget Data
The budget data is in `orcamento.xlsx`. When referencing it:
- Ensure all values match the spreadsheet exactly
- Epic 3 is the largest (1,100 HH, R$ 192,500)
- Total must always be 2,710 HH and R$ 474,250
- Hourly rate is R$ 175/HH

## Required LaTeX Packages

The template depends on these packages (defined in `lib/utc-report-template.sty`):
- `inputenc`, `fontenc` - Portuguese encoding
- `geometry` - Page layout
- `lmodern` - Modern fonts
- `graphicx` - Images
- `xcolor` - Colors
- `fancyhdr` - Headers/footers
- `titlesec` - Section styling
- `tabularx` - Flexible tables
- `booktabs` - Professional table rules
- `tcolorbox` - Styled boxes
- `hyperref` - PDF links

Ensure your LaTeX distribution has these packages installed.
