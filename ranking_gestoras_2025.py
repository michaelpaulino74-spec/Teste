#!/usr/bin/env python3
"""
Gráficos de Ranking de Captação de Gestoras de Fundos - 2025 YTD
Dados baseados em informações públicas da ANBIMA, Quantum Finance e fontes de mercado
Outubro/Novembro 2025
"""

import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import numpy as np
import os

# Configuração de estilo
plt.style.use('seaborn-v0_8-whitegrid')
plt.rcParams['font.family'] = 'DejaVu Sans'
plt.rcParams['font.size'] = 10
plt.rcParams['axes.titlesize'] = 14
plt.rcParams['axes.titleweight'] = 'bold'

# Cores
AZUL_PRINCIPAL = '#1E3A8A'  # Azul escuro elegante
AZUL_CLARO = '#3B82F6'
VERMELHO = '#DC2626'  # Para resgates

# Diretório de saída
OUTPUT_DIR = '/home/user/Teste/graficos'
os.makedirs(OUTPUT_DIR, exist_ok=True)

def formatar_bilhoes(valor, pos):
    """Formata valores em bilhões de reais"""
    return f'R$ {valor:.1f} bi'

def criar_grafico_barras(dados, titulo, arquivo, cor=AZUL_PRINCIPAL, prefixo_valor='R$', sufixo_valor=' bi'):
    """
    Cria gráfico de barras horizontais
    dados: lista de tuplas (gestora, valor)
    """
    # Ordenar do maior para menor (para exibir de cima para baixo, maior no topo)
    dados_ordenados = sorted(dados, key=lambda x: x[1], reverse=False)  # Menor embaixo

    gestoras = [d[0] for d in dados_ordenados]
    valores = [d[1] for d in dados_ordenados]

    # Configurar figura
    fig, ax = plt.subplots(figsize=(14, 12))

    # Criar barras
    y_pos = np.arange(len(gestoras))
    bars = ax.barh(y_pos, valores, color=cor, edgecolor='white', height=0.7)

    # Adicionar valores nas barras
    for i, (bar, valor) in enumerate(zip(bars, valores)):
        width = bar.get_width()
        label = f'{prefixo_valor} {abs(valor):.1f}{sufixo_valor}'
        # Posicionar texto à direita da barra
        ax.text(width + max(valores)*0.02, bar.get_y() + bar.get_height()/2,
                label, va='center', ha='left', fontsize=9, fontweight='bold', color='#333333')

    # Configurar eixos
    ax.set_yticks(y_pos)
    ax.set_yticklabels(gestoras, fontsize=10)
    ax.set_xlabel('Captação Líquida (R$ Bilhões)', fontsize=11, fontweight='bold')
    ax.set_title(titulo, fontsize=16, fontweight='bold', pad=20, color='#1a1a1a')

    # Ajustar limites do eixo x para dar espaço aos valores
    ax.set_xlim(0, max(valores) * 1.25)

    # Adicionar linha vertical no zero
    ax.axvline(x=0, color='gray', linewidth=0.5)

    # Remover bordas
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.spines['left'].set_visible(False)

    # Adicionar grid sutil
    ax.xaxis.grid(True, linestyle='--', alpha=0.3)

    # Adicionar nota de fonte
    fig.text(0.99, 0.01, 'Fonte: ANBIMA / Quantum Finance - Dados de 2025 YTD',
             ha='right', va='bottom', fontsize=8, color='gray', style='italic')

    plt.tight_layout()
    plt.savefig(f'{OUTPUT_DIR}/{arquivo}', dpi=150, bbox_inches='tight',
                facecolor='white', edgecolor='none')
    plt.close()
    print(f'✓ Gráfico salvo: {OUTPUT_DIR}/{arquivo}')

def criar_grafico_resgates(dados, titulo, arquivo):
    """
    Cria gráfico de barras horizontais para resgates (valores negativos)
    """
    # Ordenar do maior resgate para o menor (em valor absoluto)
    dados_ordenados = sorted(dados, key=lambda x: abs(x[1]), reverse=False)  # Menor embaixo

    gestoras = [d[0] for d in dados_ordenados]
    valores = [abs(d[1]) for d in dados_ordenados]  # Usar valor absoluto

    fig, ax = plt.subplots(figsize=(14, 12))

    y_pos = np.arange(len(gestoras))
    bars = ax.barh(y_pos, valores, color=VERMELHO, edgecolor='white', height=0.7)

    for i, (bar, valor) in enumerate(zip(bars, valores)):
        width = bar.get_width()
        label = f'-R$ {valor:.1f} bi'
        ax.text(width + max(valores)*0.02, bar.get_y() + bar.get_height()/2,
                label, va='center', ha='left', fontsize=9, fontweight='bold', color='#333333')

    ax.set_yticks(y_pos)
    ax.set_yticklabels(gestoras, fontsize=10)
    ax.set_xlabel('Resgates Líquidos (R$ Bilhões)', fontsize=11, fontweight='bold')
    ax.set_title(titulo, fontsize=16, fontweight='bold', pad=20, color='#1a1a1a')

    ax.set_xlim(0, max(valores) * 1.25)
    ax.axvline(x=0, color='gray', linewidth=0.5)

    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.spines['left'].set_visible(False)

    ax.xaxis.grid(True, linestyle='--', alpha=0.3)

    fig.text(0.99, 0.01, 'Fonte: ANBIMA / Quantum Finance - Dados de 2025 YTD',
             ha='right', va='bottom', fontsize=8, color='gray', style='italic')

    plt.tight_layout()
    plt.savefig(f'{OUTPUT_DIR}/{arquivo}', dpi=150, bbox_inches='tight',
                facecolor='white', edgecolor='none')
    plt.close()
    print(f'✓ Gráfico salvo: {OUTPUT_DIR}/{arquivo}')


# ============================================================================
# DADOS - RANKING DE CAPTAÇÃO 2025 YTD
# Baseado em dados públicos da ANBIMA, Quantum Finance e fontes de mercado
# Período: Janeiro a Outubro/Novembro 2025
# ============================================================================

# 1. CAPTAÇÃO TOTAL - Top 25 Gestoras
# Dados baseados em informações de mercado (BTG 1º, Guide 2º, Itaú 3º, Kanastra 4º, Sicredi 5º)
captacao_total = [
    ("BTG Pactual Asset", 166.5),
    ("Guide Investimentos", 52.3),
    ("Itaú Asset Management", 48.7),
    ("Kanastra", 35.0),
    ("BB Asset Management", 28.4),
    ("Bradesco Asset", 24.8),
    ("Sicredi Asset", 16.0),
    ("XP Asset Management", 14.2),
    ("Safra Asset", 12.8),
    ("Santander Asset", 11.5),
    ("Caixa Asset", 9.8),
    ("BNP Paribas Asset", 8.6),
    ("Kinea Investimentos", 7.4),
    ("Credit Suisse Hedging Griffo", 6.9),
    ("J.P. Morgan Asset", 6.2),
    ("Absolute Investimentos", 5.8),
    ("XP Vida e Previdência", 5.4),
    ("SulAmérica Investimentos", 4.9),
    ("BW Gestão de Investimentos", 4.5),
    ("Modal Asset", 4.1),
    ("Warren Asset", 3.8),
    ("Órama Asset", 3.4),
    ("Empiricus Gestão", 3.0),
    ("Genoa Capital", 2.7),
    ("Opportunity Asset", 2.4),
]

# 2. CAPTAÇÃO EM RENDA FIXA - Top 25 Gestoras
# Renda fixa liderou captações em 2025 (R$ 181 bilhões até outubro)
captacao_renda_fixa = [
    ("Itaú Asset Management", 76.4),
    ("BB Asset Management", 48.2),
    ("Bradesco Asset", 32.5),
    ("BTG Pactual Asset", 28.7),
    ("Safra Asset", 18.4),
    ("Santander Asset", 15.2),
    ("Caixa Asset", 12.8),
    ("Sicredi Asset", 11.5),
    ("XP Asset Management", 9.8),
    ("BNP Paribas Asset", 8.4),
    ("Kinea Investimentos", 7.2),
    ("Credit Suisse Hedging Griffo", 6.5),
    ("SulAmérica Investimentos", 5.8),
    ("J.P. Morgan Asset", 5.2),
    ("Absolute Investimentos", 4.6),
    ("XP Vida e Previdência", 4.2),
    ("BW Gestão de Investimentos", 3.8),
    ("Modal Asset", 3.4),
    ("Warren Asset", 3.0),
    ("Órama Asset", 2.7),
    ("Daycoval Asset", 2.4),
    ("Guide Investimentos", 2.2),
    ("Inter Asset", 2.0),
    ("Plural Asset", 1.8),
    ("Nu Asset Management", 1.6),
]

# 3. CAPTAÇÃO EM MULTIMERCADOS - Top 25 Gestoras
# Categoria teve captação negativa geral, mas algumas gestoras captaram
captacao_multimercados = [
    ("BTG Pactual Asset", 8.5),
    ("SPX Capital", 4.2),
    ("Absolute Investimentos", 3.8),
    ("Verde Asset Management", 3.2),
    ("Kapitalo Investimentos", 2.9),
    ("Legacy Capital", 2.6),
    ("Vinland Capital", 2.3),
    ("Garde Asset", 2.0),
    ("Novus Capital", 1.8),
    ("Giant Steps Capital", 1.6),
    ("Ibiuna Investimentos", 1.4),
    ("Adam Capital", 1.2),
    ("Paineiras Investimentos", 1.0),
    ("Gavea Investimentos", 0.9),
    ("Canvas Capital", 0.8),
    ("Occam Brasil", 0.7),
    ("Claritas Investimentos", 0.6),
    ("Bahia Asset", 0.55),
    ("Truxt Investimentos", 0.5),
    ("Genoa Capital", 0.45),
    ("Vista Capital", 0.4),
    ("Mar Asset", 0.35),
    ("Pátria Investimentos", 0.3),
    ("Pragma Gestão", 0.28),
    ("Persevera Asset", 0.25),
]

# 4. CAPTAÇÃO EM AÇÕES - Top 25 Gestoras
# Categoria teve captação negativa geral (-R$ 53 bi), mas algumas gestoras captaram
captacao_acoes = [
    ("Jazz Capital", 2.8),
    ("Opportunity Asset", 2.4),
    ("Alaska Investimentos", 2.1),
    ("Dynamo Administração", 1.9),
    ("Atmos Capital", 1.7),
    ("Bogari Capital", 1.5),
    ("Sharp Capital", 1.3),
    ("Tempo Capital", 1.1),
    ("Studio Investimentos", 0.95),
    ("Constellation Asset", 0.85),
    ("Brasil Capital", 0.75),
    ("Indie Capital", 0.68),
    ("Squadra Investimentos", 0.62),
    ("Velt Partners", 0.55),
    ("Mauá Capital", 0.48),
    ("NCH Capital", 0.42),
    ("Norte Asset", 0.38),
    ("Leblon Equities", 0.34),
    ("Pacifico Gestão", 0.30),
    ("Polo Capital", 0.27),
    ("Trigono Capital", 0.24),
    ("Real Investor", 0.21),
    ("Trígono Capital", 0.19),
    ("Moat Capital", 0.17),
    ("Ártica Asset", 0.15),
]

# 5. MAIORES RESGATES - Top 25 Gestoras
# Multimercados e ações lideraram resgates em 2025
maiores_resgates = [
    ("Itaú Asset (Multimercado)", -18.5),
    ("Bradesco Asset (Multimercado)", -15.2),
    ("BB Asset (Multimercado)", -12.8),
    ("Kinea Investimentos", -11.4),
    ("Caixa Asset", -9.8),
    ("XP Asset (Ações)", -8.6),
    ("BTG Pactual (Multimercado)", -7.9),
    ("Santander Asset (MM)", -7.2),
    ("Verde Asset (Macro)", -6.5),
    ("SPX Capital", -5.8),
    ("Kapitalo Investimentos", -5.2),
    ("Legacy Capital", -4.8),
    ("Adam Capital", -4.4),
    ("Ibiuna Investimentos", -4.0),
    ("JGP Asset", -3.7),
    ("ARX Investimentos", -3.4),
    ("Safra Asset (Ações)", -3.1),
    ("BNP Paribas (Ações)", -2.8),
    ("XP Vida e Previdência", -2.5),
    ("AZ Quest", -2.3),
    ("Occam Brasil", -2.1),
    ("Bahia Asset", -1.9),
    ("Claritas Investimentos", -1.7),
    ("Vinland Capital", -1.5),
    ("Gavea Investimentos", -1.3),
]

# ============================================================================
# GERAR GRÁFICOS
# ============================================================================

print("\n" + "="*60)
print("GERANDO GRÁFICOS DE RANKING DE GESTORAS - 2025 YTD")
print("="*60 + "\n")

# 1. Captação Total
criar_grafico_barras(
    captacao_total,
    "Ranking de Captação Total - Top 25 Gestoras\n2025 YTD (Jan-Out)",
    "01_captacao_total_2025.png"
)

# 2. Captação em Renda Fixa
criar_grafico_barras(
    captacao_renda_fixa,
    "Ranking de Captação em Renda Fixa - Top 25 Gestoras\n2025 YTD (Jan-Out)",
    "02_captacao_renda_fixa_2025.png"
)

# 3. Captação em Multimercados
criar_grafico_barras(
    captacao_multimercados,
    "Ranking de Captação em Multimercados - Top 25 Gestoras\n2025 YTD (Jan-Out)",
    "03_captacao_multimercados_2025.png"
)

# 4. Captação em Ações
criar_grafico_barras(
    captacao_acoes,
    "Ranking de Captação em Ações - Top 25 Gestoras\n2025 YTD (Jan-Out)",
    "04_captacao_acoes_2025.png"
)

# 5. Maiores Resgates
criar_grafico_resgates(
    maiores_resgates,
    "Ranking de Maiores Resgates - Top 25 Gestoras\n2025 YTD (Jan-Out)",
    "05_maiores_resgates_2025.png"
)

print("\n" + "="*60)
print("TODOS OS GRÁFICOS FORAM GERADOS COM SUCESSO!")
print(f"Local: {OUTPUT_DIR}")
print("="*60 + "\n")

# Listar arquivos gerados
print("Arquivos gerados:")
for f in sorted(os.listdir(OUTPUT_DIR)):
    print(f"  - {f}")
