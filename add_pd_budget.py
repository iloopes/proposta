# -*- coding: utf-8 -*-
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from copy import copy

# Carregar o workbook existente
wb = openpyxl.load_workbook('orcamento.xlsx')

# Criar nova aba para P&D ENGIE
ws_pd = wb.create_sheet('P&D ENGIE')

# Estilos
header_fill = PatternFill(start_color='184919', end_color='184919', fill_type='solid')  # Genesis red
header_font = Font(bold=True, color='FFFFFF', size=11)
subheader_fill = PatternFill(start_color='6C757D', end_color='6C757D', fill_type='solid')  # Genesis gray
subheader_font = Font(bold=True, color='FFFFFF', size=10)
bold_font = Font(bold=True)
total_fill = PatternFill(start_color='E8E9EA', end_color='E8E9EA', fill_type='solid')
border = Border(
    left=Side(style='thin'),
    right=Side(style='thin'),
    top=Side(style='thin'),
    bottom=Side(style='thin')
)

# Definir larguras das colunas
ws_pd.column_dimensions['A'].width = 8
ws_pd.column_dimensions['B'].width = 55
ws_pd.column_dimensions['C'].width = 12
ws_pd.column_dimensions['D'].width = 18
ws_pd.column_dimensions['E'].width = 12

# Cabeçalho do projeto
row = 1
ws_pd.merge_cells(f'A{row}:E{row}')
cell = ws_pd[f'A{row}']
cell.value = 'PROJETO P&D ENGIE - SISTEMA DE DETECÇÃO DE ANOMALIAS EM BUCHAS CAPACITIVAS'
cell.font = Font(bold=True, size=14, color='184919')
cell.alignment = Alignment(horizontal='center', vertical='center')

# Informações do projeto
row += 2
ws_pd[f'A{row}'] = 'Cliente:'
ws_pd[f'B{row}'] = 'ENGIE'
ws_pd[f'A{row}'].font = bold_font

row += 1
ws_pd[f'A{row}'] = 'Projeto:'
ws_pd[f'B{row}'] = 'P&D - Predição de Falhas em Buchas Capacitivas'
ws_pd[f'A{row}'].font = bold_font

row += 1
ws_pd[f'A{row}'] = 'Prazo:'
ws_pd[f'B{row}'] = 'Janeiro 2026 - Setembro 2026 (9 meses)'
ws_pd[f'A{row}'].font = bold_font

row += 1
ws_pd[f'A{row}'] = 'Taxa Horária:'
ws_pd[f'B{row}'] = 'R$ 175,00'
ws_pd[f'A{row}'].font = bold_font

# Cabeçalho da tabela
row += 2
headers = ['ID', 'Épico / Tarefa', 'HH', 'Valor (R$)', '% Total']
for col, header in enumerate(headers, start=1):
    cell = ws_pd.cell(row=row, column=col)
    cell.value = header
    cell.font = header_font
    cell.fill = header_fill
    cell.alignment = Alignment(horizontal='center', vertical='center')
    cell.border = border

# Épico 1: Preparação e Engenharia de Dados
row += 1
epics_data = [
    {
        'id': '1',
        'name': 'ÉPICO 1: Preparação e Engenharia de Dados',
        'tasks': [
            ('1.1', 'Coleta e integração de dados do PI System', 100),
            ('1.2', 'Limpeza e tratamento de dados históricos', 120),
            ('1.3', 'Feature Engineering avançado', 240),
            ('1.4', 'Validação de qualidade de dados', 60),
            ('1.5', 'Criação de datasets de treino/validação', 80),
        ]
    },
    {
        'id': '2',
        'name': 'ÉPICO 2: Desenvolvimento de Modelos de IA',
        'tasks': [
            ('2.1', 'Classificador de mudanças relevantes', 200),
            ('2.2', 'Modelos baseline de referência', 100),
            ('2.3', 'Physics-Informed Machine Learning', 220),
            ('2.4', 'Ensemble Methods', 130),
            ('2.5', 'Classificador de gravidade (Baixa/Média/Alta)', 180),
            ('2.6', 'Módulo de prognóstico temporal', 200),
            ('2.7', 'Validação cruzada com alarmes BM', 120),
        ]
    },
    {
        'id': '3',
        'name': 'ÉPICO 3: Explainability e Interpretabilidade',
        'tasks': [
            ('3.1', 'Implementação de SHAP', 100),
            ('3.2', 'Implementação de LIME', 80),
            ('3.3', 'Attention Mechanisms', 70),
            ('3.4', 'Feature Importance Analysis', 50),
            ('3.5', 'Counterfactual Explanations', 70),
            ('3.6', 'Dashboards de visualização de explicações', 100),
        ]
    },
    {
        'id': '4',
        'name': 'ÉPICO 4: MLOps e Infraestrutura',
        'tasks': [
            ('4.1', 'Setup MLflow e Model Registry', 70),
            ('4.2', 'Pipeline de Continuous Training', 130),
            ('4.3', 'Model Monitoring e Data Drift Detection', 100),
            ('4.4', 'Versionamento de datasets e código', 50),
            ('4.5', 'Deploy em ambiente de produção', 90),
        ]
    },
    {
        'id': '5',
        'name': 'ÉPICO 5: Integrações de Sistemas',
        'tasks': [
            ('5.1', 'Integração completa com OSIsoft PI System', 160),
            ('5.2', 'Criação e gestão de tags PI', 70),
            ('5.3', 'Integração com Grafana CMA', 130),
            ('5.4', 'APIs RESTful para sistemas ENGIE', 100),
            ('5.5', 'Webhook notifications', 50),
            ('5.6', 'Dashboard de monitoramento básico', 100),
        ]
    },
    {
        'id': '6',
        'name': 'ÉPICO 6: Validação e Testes',
        'tasks': [
            ('6.1', 'Cross-Validation Temporal', 90),
            ('6.2', 'Walk-Forward Validation', 70),
            ('6.3', 'Validação com especialistas ENGIE', 100),
            ('6.4', 'Testes de estresse e edge cases', 90),
            ('6.5', 'Backtesting com falhas históricas', 100),
            ('6.6', 'Testes em ambiente piloto', 130),
        ]
    },
    {
        'id': '7',
        'name': 'ÉPICO 7: Documentação e Transferência',
        'tasks': [
            ('7.1', 'Relatórios de progresso mensais', 90),
            ('7.2', 'Relatório técnico final', 150),
            ('7.3', 'Documentação de código', 100),
            ('7.4', 'Guias de operação', 80),
            ('7.5', 'Apresentações executivas', 50),
            ('7.6', 'Workshop de transferência de conhecimento', 25),
        ]
    },
]

total_hh = 0
total_valor = 0

for epic_data in epics_data:
    # Linha do épico (subheader)
    ws_pd.merge_cells(f'A{row}:B{row}')
    cell = ws_pd[f'A{row}']
    cell.value = f"{epic_data['id']} - {epic_data['name']}"
    cell.font = subheader_font
    cell.fill = subheader_fill
    cell.alignment = Alignment(horizontal='left', vertical='center')

    for col in range(1, 6):
        ws_pd.cell(row=row, column=col).fill = subheader_fill
        ws_pd.cell(row=row, column=col).border = border

    row += 1

    # Tarefas do épico
    epic_hh = 0
    epic_valor = 0

    for task_id, task_name, hh in epic_data['tasks']:
        valor = hh * 175
        epic_hh += hh
        epic_valor += valor

        ws_pd[f'A{row}'] = task_id
        ws_pd[f'B{row}'] = task_name
        ws_pd[f'C{row}'] = hh
        ws_pd[f'D{row}'] = valor
        ws_pd[f'D{row}'].number_format = 'R$ #,##0.00'

        for col in range(1, 5):
            ws_pd.cell(row=row, column=col).border = border
            ws_pd.cell(row=row, column=col).alignment = Alignment(horizontal='left' if col == 2 else 'center', vertical='center')

        row += 1

    # Subtotal do épico
    ws_pd.merge_cells(f'A{row}:B{row}')
    cell = ws_pd[f'A{row}']
    cell.value = f'SUBTOTAL ÉPICO {epic_data["id"]}'
    cell.font = bold_font
    cell.fill = total_fill
    cell.alignment = Alignment(horizontal='right', vertical='center')

    ws_pd[f'C{row}'] = epic_hh
    ws_pd[f'C{row}'].font = bold_font
    ws_pd[f'C{row}'].fill = total_fill
    ws_pd[f'C{row}'].alignment = Alignment(horizontal='center', vertical='center')
    ws_pd[f'C{row}'].border = border

    ws_pd[f'D{row}'] = epic_valor
    ws_pd[f'D{row}'].font = bold_font
    ws_pd[f'D{row}'].fill = total_fill
    ws_pd[f'D{row}'].number_format = 'R$ #,##0.00'
    ws_pd[f'D{row}'].alignment = Alignment(horizontal='center', vertical='center')
    ws_pd[f'D{row}'].border = border

    ws_pd[f'E{row}'].fill = total_fill
    ws_pd[f'E{row}'].border = border

    total_hh += epic_hh
    total_valor += epic_valor

    row += 1

# Total geral
row += 1
ws_pd.merge_cells(f'A{row}:B{row}')
cell = ws_pd[f'A{row}']
cell.value = 'TOTAL PROJETO P&D ENGIE'
cell.font = Font(bold=True, size=12, color='FFFFFF')
cell.fill = header_fill
cell.alignment = Alignment(horizontal='right', vertical='center')

ws_pd[f'C{row}'] = total_hh
ws_pd[f'C{row}'].font = Font(bold=True, size=12, color='FFFFFF')
ws_pd[f'C{row}'].fill = header_fill
ws_pd[f'C{row}'].alignment = Alignment(horizontal='center', vertical='center')
ws_pd[f'C{row}'].border = border

ws_pd[f'D{row}'] = total_valor
ws_pd[f'D{row}'].font = Font(bold=True, size=12, color='FFFFFF')
ws_pd[f'D{row}'].fill = header_fill
ws_pd[f'D{row}'].number_format = 'R$ #,##0.00'
ws_pd[f'D{row}'].alignment = Alignment(horizontal='center', vertical='center')
ws_pd[f'D{row}'].border = border

ws_pd[f'E{row}'] = '100%'
ws_pd[f'E{row}'].font = Font(bold=True, size=12, color='FFFFFF')
ws_pd[f'E{row}'].fill = header_fill
ws_pd[f'E{row}'].alignment = Alignment(horizontal='center', vertical='center')
ws_pd[f'E{row}'].border = border

# Calcular percentuais
row_start = 9  # Primeira linha de dados após cabeçalho
current_row = row_start

for epic_data in epics_data:
    current_row += 1  # Pular linha do épico

    for _ in epic_data['tasks']:
        current_row += 1

    # Adicionar percentual no subtotal
    subtotal_valor = ws_pd[f'D{current_row}'].value
    percentual = (subtotal_valor / total_valor) * 100
    ws_pd[f'E{current_row}'] = f'{percentual:.1f}%'
    ws_pd[f'E{current_row}'].font = bold_font
    ws_pd[f'E{current_row}'].fill = total_fill
    ws_pd[f'E{current_row}'].alignment = Alignment(horizontal='center', vertical='center')
    ws_pd[f'E{current_row}'].border = border

    current_row += 1

# Resumo executivo
row += 3
ws_pd.merge_cells(f'A{row}:E{row}')
cell = ws_pd[f'A{row}']
cell.value = 'RESUMO EXECUTIVO'
cell.font = Font(bold=True, size=12, color='184919')
cell.alignment = Alignment(horizontal='center', vertical='center')

row += 2
ws_pd[f'A{row}'] = 'Total de Horas:'
ws_pd[f'B{row}'] = f'{total_hh:,} HH'
ws_pd[f'A{row}'].font = bold_font

row += 1
ws_pd[f'A{row}'] = 'Investimento Total:'
ws_pd[f'B{row}'] = f'R$ {total_valor:,.2f}'
ws_pd[f'A{row}'].font = bold_font
ws_pd[f'B{row}'].font = Font(bold=True, size=11, color='184919')

row += 1
ws_pd[f'A{row}'] = 'Taxa Horária:'
ws_pd[f'B{row}'] = 'R$ 175,00/hora'
ws_pd[f'A{row}'].font = bold_font

row += 1
ws_pd[f'A{row}'] = 'Prazo de Execução:'
ws_pd[f'B{row}'] = '9 meses (Janeiro - Setembro 2026)'
ws_pd[f'A{row}'].font = bold_font

# Salvar o workbook
wb.save('orcamento.xlsx')

print(f"[OK] Nova aba 'P&D ENGIE' criada com sucesso!")
print(f"[OK] Total de Horas: {total_hh:,} HH")
print(f"[OK] Investimento Total: R$ {total_valor:,.2f}")
print(f"[OK] Numero de Epicos: {len(epics_data)}")
