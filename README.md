# Guia de Execução

Este repositório contém os materiais do boletim de fundos (imagens geradas e um script Python). Para visualizar o código React compartilhado na conversa anterior, é necessário copiá-lo para um projeto React local. Abaixo estão as instruções para rodar tanto o script Python quanto o exemplo em React.

## 1. Gerar os gráficos em Python
1. Crie e ative um ambiente virtual (opcional, mas recomendado):
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```
2. Instale as dependências necessárias:
   ```bash
   pip install matplotlib numpy
   ```
3. Execute o script que gera as imagens dos rankings:
   ```bash
   python ranking_gestoras_2025.py
   ```
   As imagens serão salvas na pasta `graficos/`.

## 2. Rodar o exemplo em React (recharts)
1. Crie um projeto React (por exemplo, com Vite):
   ```bash
   npm create vite@latest boletim-anbima -- --template react
   cd boletim-anbima
   npm install
   ```
2. Instale o `recharts` e `tailwindcss` (para as classes utilizadas no exemplo):
   ```bash
   npm install recharts
   npm install -D tailwindcss postcss autoprefixer
   npx tailwindcss init -p
   ```
3. Configure o Tailwind adicionando as diretivas ao `src/index.css` (ou arquivo equivalente):
   ```css
   @tailwind base;
   @tailwind components;
   @tailwind utilities;
   ```
4. Substitua o conteúdo de `src/App.jsx` pelo código React fornecido (ajuste os imports conforme o template). Certifique-se de exportar o componente como `default`.
5. Rode o servidor de desenvolvimento:
   ```bash
   npm run dev
   ```
   Abra o endereço indicado (por padrão, http://localhost:5173) para ver os gráficos.

> Dica: se você só quiser renderizar o gráfico rapidamente, também pode usar um ambiente como CodeSandbox ou StackBlitz e colar o código diretamente em um projeto React + Recharts.
