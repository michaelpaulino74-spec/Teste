#!/usr/bin/env python3
"""
Gráficos de Ranking de Captação de Gestoras de Fundos - 2025 YTD
Dados baseados em informações públicas da ANBIMA
Dezembro/2025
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
    fig.text(0.99, 0.01, 'Fonte: ANBIMA - Dados de 2025 YTD (Jan-Dez)',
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

    fig.text(0.99, 0.01, 'Fonte: ANBIMA - Dados de 2025 YTD (Jan-Dez)',
             ha='right', va='bottom', fontsize=8, color='gray', style='italic')

    plt.tight_layout()
    plt.savefig(f'{OUTPUT_DIR}/{arquivo}', dpi=150, bbox_inches='tight',
                facecolor='white', edgecolor='none')
    plt.close()
    print(f'✓ Gráfico salvo: {OUTPUT_DIR}/{arquivo}')


# ============================================================================
# DADOS - RANKING DE CAPTAÇÃO 2025 YTD (Janeiro a Dezembro)
# Baseado em dados oficiais da ANBIMA - Dezembro/2025
# ============================================================================

# 1. CAPTAÇÃO TOTAL - Top 25 Gestoras
captacao_total = [
    ("BTG Pactual Asset", 72.4),
    ("Guide Investimentos", 60.6),
    ("Itaú Asset Management", 33.7),
    ("XP Asset Management", 18.4),
    ("BW Gestão de Investimentos", 16.8),
    ("Sicredi Asset", 16.5),
    ("BRL DTVM", 10.4),
    ("Bradesco Asset", 10.2),
    ("Kanastra", 9.8),
    ("Regia Capital", 9.4),
    ("Dynamo Administração", 7.5),
    ("JGP Gestão de Crédito", 6.3),
    ("Vinland Capital", 6.2),
    ("ARX Investimentos", 6.1),
    ("Mapfre Investimentos", 5.9),
    ("Guide Gestão de Recursos", 5.8),
    ("TMF Brasil", 5.7),
    ("Vert Gestora", 5.6),
    ("Valora Investimentos", 5.4),
    ("Absolute Investimentos", 5.2),
    ("Porto Seguro Investimentos", 4.9),
    ("Sicoob DTVM", 4.6),
    ("Investcoop Asset", 4.4),
    ("Blue Solutions", 4.3),
    ("North Sea Capital", 4.3),
]

# 2. CAPTAÇÃO EM RENDA FIXA - Top 25 Gestoras
captacao_renda_fixa = [
    ("Guide Investimentos", 39.7),
    ("Bradesco Asset", 22.8),
    ("BTG Pactual Asset", 17.3),
    ("Sicredi Asset", 14.7),
    ("Itaú Asset Management", 11.8),
    ("Absolute Investimentos", 10.9),
    ("Guide Gestão de Recursos", 6.9),
    ("Petros", 6.8),
    ("Mapfre Investimentos", 6.8),
    ("Porto Seguro Investimentos", 5.4),
    ("Vinland Capital", 5.2),
    ("Regia Capital", 4.6),
    ("Kinea Investimentos", 4.6),
    ("Funcef", 4.3),
    ("ARX Investimentos", 4.2),
    ("Sicoob DTVM", 4.2),
    ("Investcoop Asset", 4.1),
    ("Legacy Capital", 3.1),
    ("Tivio Capital", 2.9),
    ("Sparta", 2.7),
    ("Santander Asset", 2.6),
    ("BNB", 2.6),
    ("Icatu Vanguarda", 2.6),
    ("Occam Brasil", 2.3),
    ("Caixa Asset", 2.2),
]

# 3. CAPTAÇÃO EM MULTIMERCADOS - Top 25 Gestoras
captacao_multimercados = [
    ("XP Asset Management", 14.5),
    ("Guide Investimentos", 7.5),
    ("BW Gestão de Investimentos", 7.3),
    ("Itaú Asset Management", 5.4),
    ("Bradesco Asset", 5.0),
    ("Banco Citibank", 4.3),
    ("BTG Pactual Asset", 3.6),
    ("We Capital", 3.3),
    ("Galapagos Capital", 3.1),
    ("Redwood Administração", 2.7),
    ("North Sea Capital", 2.1),
    ("JGP Gestão de Crédito", 2.0),
    ("Trustee DTVM", 1.7),
    ("Blue Solutions", 1.6),
    ("Lumina Capital", 1.5),
    ("Funpresp Jud", 1.5),
    ("Fapes", 1.4),
    ("DG Administração", 1.4),
    ("Asarock Asset", 1.3),
    ("O3 Gestão de Recursos", 1.2),
    ("H2 Kapital", 1.2),
    ("Libertas Asset", 1.0),
    ("Opportunity Asset", 0.9),
    ("ASA", 0.9),
    ("America P.E.", 0.9),
]

# 4. CAPTAÇÃO EM AÇÕES - Top 25 Gestoras
captacao_acoes = [
    ("BW Gestão de Investimentos", 9.5),
    ("Dynamo Administração", 7.6),
    ("Nova Futura Gestora", 2.6),
    ("Guide Investimentos", 1.6),
    ("O3 Gestão de Recursos", 1.4),
    ("VGR Gestão de Recursos", 1.1),
    ("Macam Asset", 0.9),
    ("Blue Solutions", 0.9),
    ("Perenne Investimentos", 0.8),
    ("JGP Equities", 0.7),
    ("Ibiuna Investimentos", 0.7),
    ("UV Gestora", 0.6),
    ("Turim 21 Investimentos", 0.5),
    ("Luxor Investimentos", 0.5),
    ("Taboaco Nieckele", 0.4),
    ("WHG Capital", 0.4),
    ("Alpha Key Capital", 0.4),
    ("WHG Asset Management", 0.4),
    ("TB Capital", 0.3),
    ("Lakewood Gestão", 0.3),
    ("Bayes Capital", 0.3),
    ("Latache Gestão", 0.3),
    ("Portofino Gestão", 0.2),
    ("Mongeral Aegon RV", 0.2),
    ("Brainvest", 0.2),
]

# 5. MAIORES RESGATES - Top 25 Gestoras
maiores_resgates = [
    ("BB Asset Management", -121.5),
    ("Safra Asset", -68.2),
    ("Fundação Cesp", -22.7),
    ("Credit Suisse Hedging Griffo", -17.5),
    ("Reag Investimentos", -10.3),
    ("Plural", -7.9),
    ("BNP Paribas Asset", -7.9),
    ("Capitânia Investimentos", -6.2),
    ("Gávea Investimentos", -5.8),
    ("Verde Asset Management", -5.7),
    ("SPX Capital", -5.0),
    ("Santander Asset", -4.9),
    ("JGP Gestão de Recursos", -4.1),
    ("Clave Gestora", -3.7),
    ("Ibiuna Investimentos", -3.6),
    ("Lanx Capital", -3.4),
    ("Kinea Investimentos", -3.3),
    ("Eurovest Asset", -3.2),
    ("Pragma", -3.1),
    ("Península Patrimonial", -3.1),
    ("Legacy Capital", -3.0),
    ("Principal Asset", -3.0),
    ("Sueste Capital", -2.9),
    ("AZ Quest Investimentos", -2.8),
    ("Prisma Capital", -2.8),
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
    "Ranking de Captação Total - Top 25 Gestoras\n2025 YTD (Jan-Dez)",
    "01_captacao_total_2025.png"
)

# 2. Captação em Renda Fixa
criar_grafico_barras(
    captacao_renda_fixa,
    "Ranking de Captação em Renda Fixa - Top 25 Gestoras\n2025 YTD (Jan-Dez)",
    "02_captacao_renda_fixa_2025.png"
)

# 3. Captação em Multimercados
criar_grafico_barras(
    captacao_multimercados,
    "Ranking de Captação em Multimercados - Top 25 Gestoras\n2025 YTD (Jan-Dez)",
    "03_captacao_multimercados_2025.png"
)

# 4. Captação em Ações
criar_grafico_barras(
    captacao_acoes,
    "Ranking de Captação em Ações - Top 25 Gestoras\n2025 YTD (Jan-Dez)",
    "04_captacao_acoes_2025.png"
)

# 5. Maiores Resgates
criar_grafico_resgates(
    maiores_resgates,
    "Ranking de Maiores Resgates - Top 25 Gestoras\n2025 YTD (Jan-Dez)",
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
