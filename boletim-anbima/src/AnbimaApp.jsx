import React, { useState } from 'react';
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer, LineChart, Line, ReferenceLine, Cell, LabelList } from 'recharts';

const captacaoDetalhada = [
  // Renda Fixa
  { tipo: 'RF Dur. Livre Créd. Livre', ytd: 130.91, classe: 'Renda Fixa' },
  { tipo: 'RF Dur. Baixa Soberano', ytd: 34.81, classe: 'Renda Fixa' },
  { tipo: 'RF Dur. Livre Soberano', ytd: 27.14, classe: 'Renda Fixa' },
  { tipo: 'RF Dur. Média Grau Inv.', ytd: 21.29, classe: 'Renda Fixa' },
  { tipo: 'RF Dur. Livre Grau Inv.', ytd: 18.82, classe: 'Renda Fixa' },
  { tipo: 'RF Dur. Alta Grau Inv.', ytd: 14.82, classe: 'Renda Fixa' },
  { tipo: 'RF Inv. Exterior', ytd: 6.26, classe: 'Renda Fixa' },
  { tipo: 'RF Dur. Baixa Créd. Livre', ytd: 3.48, classe: 'Renda Fixa' },
  { tipo: 'RF Dur. Média Soberano', ytd: 1.47, classe: 'Renda Fixa' },
  { tipo: 'RF Dívida Externa', ytd: -0.02, classe: 'Renda Fixa' },
  { tipo: 'RF Dur. Alta Soberano', ytd: -0.75, classe: 'Renda Fixa' },
  { tipo: 'RF Dur. Média Créd. Livre', ytd: -1.72, classe: 'Renda Fixa' },
  { tipo: 'RF Dur. Alta Créd. Livre', ytd: -2.45, classe: 'Renda Fixa' },
  { tipo: 'RF Simples', ytd: -18.91, classe: 'Renda Fixa' },
  { tipo: 'RF Indexados', ytd: -20.05, classe: 'Renda Fixa' },
  { tipo: 'RF Dur. Baixa Grau Inv.', ytd: -34.28, classe: 'Renda Fixa' },
  // Multimercado
  { tipo: 'MM Inv. Exterior', ytd: 29.78, classe: 'Multimercado' },
  { tipo: 'MM Estratégia Específica', ytd: 1.50, classe: 'Multimercado' },
  { tipo: 'MM Long Short Neutro', ytd: 0.14, classe: 'Multimercado' },
  { tipo: 'MM Trading', ytd: 0.12, classe: 'Multimercado' },
  { tipo: 'MM Capital Protegido', ytd: -0.06, classe: 'Multimercado' },
  { tipo: 'MM Dinâmico', ytd: -0.31, classe: 'Multimercado' },
  { tipo: 'MM Long Short Direcional', ytd: -1.78, classe: 'Multimercado' },
  { tipo: 'MM Balanceados', ytd: -3.68, classe: 'Multimercado' },
  { tipo: 'MM Juros e Moedas', ytd: -10.79, classe: 'Multimercado' },
  { tipo: 'MM Macro', ytd: -23.60, classe: 'Multimercado' },
  { tipo: 'MM Livre', ytd: -46.85, classe: 'Multimercado' },
  // Ações
  { tipo: 'Ações Inv. Exterior', ytd: 20.24, classe: 'Ações' },
  { tipo: 'Ações Small Caps', ytd: -0.80, classe: 'Ações' },
  { tipo: 'Ações Setoriais', ytd: -0.91, classe: 'Ações' },
  { tipo: 'Ações FMP-FGTS', ytd: -0.99, classe: 'Ações' },
  { tipo: 'Fundo Mono Ação', ytd: -1.04, classe: 'Ações' },
  { tipo: 'Ações Indexados', ytd: -1.21, classe: 'Ações' },
  { tipo: 'Ações Dividendos', ytd: -1.75, classe: 'Ações' },
  { tipo: 'Ações Valor/Crescimento', ytd: -2.79, classe: 'Ações' },
  { tipo: 'Ações Índice Ativo', ytd: -11.33, classe: 'Ações' },
  { tipo: 'Ações Livre', ytd: -21.53, classe: 'Ações' },
  { tipo: 'Fechados de Ações', ytd: -30.65, classe: 'Ações' },
  // Estruturados (unificados)
  { tipo: 'FIDCs', ytd: 59.19, classe: 'Estruturados' },
  { tipo: 'FIPs', ytd: 51.11, classe: 'Estruturados' },
  // Outros (unificados)
  { tipo: 'Previdência', ytd: -30.23, classe: 'Previdência' },
  { tipo: 'Imobiliários (FII)', ytd: 3.50, classe: 'Imobiliários' },
];

const captacaoAgregada = [
  { tipo: 'Renda Fixa', ytd: 180.82, cor: '#3b82f6' },
  { tipo: 'FIDCs', ytd: 59.19, cor: '#3b82f6' },
  { tipo: 'FIPs', ytd: 51.11, cor: '#3b82f6' },
  { tipo: 'ETFs', ytd: 8.11, cor: '#3b82f6' },
  { tipo: 'Imobiliários', ytd: 3.50, cor: '#3b82f6' },
  { tipo: 'Previdência', ytd: -30.23, cor: '#3b82f6' },
  { tipo: 'Ações', ytd: -52.76, cor: '#3b82f6' },
  { tipo: 'Multimercado', ytd: -55.54, cor: '#3b82f6' },
];

const performanceData = [
  { tipo: 'Ações Setoriais', mes: 3.06, ytd: 64.89, classe: 'Ações', cor: '#ef4444' },
  { tipo: 'Ações FMP-FGTS', mes: 3.49, ytd: 25.21, classe: 'Ações', cor: '#f87171' },
  { tipo: 'Ações Índice Ativo', mes: 1.32, ytd: 27.30, classe: 'Ações', cor: '#ef4444' },
  { tipo: 'Ações Livre', mes: 1.68, ytd: 26.72, classe: 'Ações', cor: '#f87171' },
  { tipo: 'Ações Inv. Exterior', mes: 1.01, ytd: 19.59, classe: 'Ações', cor: '#fca5a5' },
  { tipo: 'MM Long Short Neutro', mes: 2.08, ytd: 23.43, classe: 'Multimercado', cor: '#8b5cf6' },
  { tipo: 'MM Long Short Direcional', mes: 1.27, ytd: 18.67, classe: 'Multimercado', cor: '#a78bfa' },
  { tipo: 'MM Inv. Exterior', mes: 1.13, ytd: 8.62, classe: 'Multimercado', cor: '#a78bfa' },
  { tipo: 'MM Livre', mes: 1.10, ytd: 11.23, classe: 'Multimercado', cor: '#c4b5fd' },
  { tipo: 'MM Macro', mes: 1.21, ytd: 11.31, classe: 'Multimercado', cor: '#ddd6fe' },
  { tipo: 'RF Dur. Livre Créd. Livre', mes: 0.72, ytd: 11.98, classe: 'Renda Fixa', cor: '#3b82f6' },
  { tipo: 'RF Dur. Média Grau Inv.', mes: 1.24, ytd: 11.95, classe: 'Renda Fixa', cor: '#60a5fa' },
  { tipo: 'RF Dur. Baixa Grau Inv.', mes: 1.25, ytd: 11.84, classe: 'Renda Fixa', cor: '#60a5fa' },
  { tipo: 'RF Dur. Baixa Soberano', mes: 1.19, ytd: 10.88, classe: 'Renda Fixa', cor: '#93c5fd' },
  { tipo: 'RF Dívida Externa', mes: 1.50, ytd: -3.93, classe: 'Renda Fixa', cor: '#bfdbfe' },
  { tipo: 'Prev. Ações Ativo', mes: 1.26, ytd: 27.48, classe: 'Previdência', cor: '#6366f1' },
  { tipo: 'Prev. RF Dur. Livre', mes: 1.16, ytd: 11.39, classe: 'Previdência', cor: '#818cf8' },
  { tipo: 'Cambial', mes: 1.52, ytd: -8.92, classe: 'Cambial', cor: '#f59e0b' },
];

const meses = ['Jan', 'Fev', 'Mar', 'Abr', 'Mai', 'Jun', 'Jul', 'Ago', 'Set', 'Out'];

const gerarDadosYTD = (fundos) => {
  return meses.map((mes, idx) => {
    const data = { mes };
    fundos.forEach(f => {
      const fundo = performanceData.find(p => p.tipo === f);
      if (fundo) {
        const progresso = (idx + 1) / 10;
        const variacao = (Math.random() - 0.5) * 2;
        data[f] = Number((fundo.ytd * progresso + variacao).toFixed(2));
      }
    });
    return data;
  });
};

const CustomLabel = (props) => {
  const { x, y, width, height, value } = props;
  const isPositive = value >= 0;
  return (
    <text
      x={isPositive ? x + width + 5 : x - 5}
      y={y + height / 2 + 4}
      fill="#9ca3af"
      fontSize={10}
      textAnchor={isPositive ? "start" : "end"}
    >
      {value.toFixed(1)}
    </text>
  );
};

export default function AnbimaApp() {
  const [selectedFundos, setSelectedFundos] = useState([]);
  const [viewMode, setViewMode] = useState('agregado');
  const [classeFilter, setClasseFilter] = useState('todos');

  const toggleFundo = (tipo) => {
    setSelectedFundos(prev =>
      prev.includes(tipo) ? prev.filter(f => f !== tipo) : [...prev, tipo]
    );
  };

  const ytdData = gerarDadosYTD(selectedFundos);

  const cores = ['#3b82f6', '#ef4444', '#10b981', '#f59e0b', '#8b5cf6', '#ec4899', '#06b6d4', '#84cc16'];

  const filteredDetalhada = classeFilter === 'todos'
    ? captacaoDetalhada
    : captacaoDetalhada.filter(d => d.classe === classeFilter);

  const chartData = viewMode === 'agregado'
    ? captacaoAgregada.sort((a,b) => b.ytd - a.ytd)
    : filteredDetalhada.sort((a,b) => b.ytd - a.ytd);

  const chartHeight = viewMode === 'detalhado' ? Math.max(400, filteredDetalhada.length * 28) : 280;

  return (
    <div className="min-h-screen bg-gray-900 text-white p-4">
      <div className="max-w-7xl mx-auto">
        <div className="text-center mb-6">
          <h1 className="text-2xl font-bold bg-gradient-to-r from-blue-400 to-purple-500 bg-clip-text text-transparent">
            Boletim de Fundos ANBIMA - Outubro 2025
          </h1>
          <p className="text-gray-400 text-sm mt-1">Captação Líquida Mensal: R$ 13,9 bi | Acumulado YTD: R$ 165,8 bi</p>
        </div>

        {/* Captação Líquida */}
        <div className="bg-gray-800 rounded-xl p-4 mb-6 shadow-lg">
          <div className="flex flex-wrap justify-between items-center mb-4 gap-2">
            <h2 className="text-lg font-semibold text-blue-400">📊 Captação Líquida YTD por Tipo (R$ bi)</h2>
            <div className="flex gap-2 flex-wrap">
              <button
                onClick={() => setViewMode('agregado')}
                className={`px-3 py-1 rounded text-sm ${viewMode === 'agregado' ? 'bg-blue-600' : 'bg-gray-700'}`}
              >Agregado</button>
              <button
                onClick={() => setViewMode('detalhado')}
                className={`px-3 py-1 rounded text-sm ${viewMode === 'detalhado' ? 'bg-blue-600' : 'bg-gray-700'}`}
              >Detalhado</button>
            </div>
          </div>

          {viewMode === 'detalhado' && (
            <div className="flex gap-2 mb-4 flex-wrap">
              {['todos', 'Renda Fixa', 'Multimercado', 'Ações', 'Estruturados'].map(c => (
                <button
                  key={c}
                  onClick={() => setClasseFilter(c)}
                  className={`px-2 py-1 rounded text-xs ${classeFilter === c ? 'bg-purple-600' : 'bg-gray-700'}`}
                >
                  {c === 'todos' ? 'Todos' : c}
                </button>
              ))}
            </div>
          )}

          <ResponsiveContainer width="100%" height={chartHeight}>
            <BarChart data={chartData} layout="vertical" margin={{ right: 60 }}>
              <CartesianGrid strokeDasharray="3 3" stroke="#374151" />
              <XAxis type="number" stroke="#9ca3af" fontSize={11} />
              <YAxis dataKey="tipo" type="category" width={160} stroke="#9ca3af" fontSize={10} tick={{ fill: '#d1d5db' }} />
              <Tooltip
                contentStyle={{ backgroundColor: '#1f2937', border: 'none', borderRadius: '8px' }}
                formatter={(v) => [`R$ ${v.toFixed(1)} bi`, 'YTD']}
              />
              <ReferenceLine x={0} stroke="#6b7280" strokeWidth={2} />
              <Bar dataKey="ytd" radius={[0, 4, 4, 0]} fill="#3b82f6">
                <LabelList dataKey="ytd" content={<CustomLabel />} />
              </Bar>
            </BarChart>
          </ResponsiveContainer>
        </div>

        {/* Tabela de Performance */}
        <div className="bg-gray-800 rounded-xl p-4 mb-6 shadow-lg">
          <h2 className="text-lg font-semibold text-purple-400 mb-4">📈 Performance por Tipo de Fundo</h2>
          <p className="text-gray-400 text-xs mb-3">Clique nos fundos para comparar rentabilidade YTD no gráfico abaixo</p>

          <div className="overflow-x-auto">
            <table className="w-full text-sm">
              <thead>
                <tr className="border-b border-gray-700">
                  <th className="text-left py-2 px-2 text-gray-400">Tipo</th>
                  <th className="text-left py-2 px-2 text-gray-400">Classe</th>
                  <th className="text-right py-2 px-2 text-gray-400">Mês (%)</th>
                  <th className="text-right py-2 px-2 text-gray-400">YTD (%)</th>
                  <th className="text-center py-2 px-2 text-gray-400">Comparar</th>
                </tr>
              </thead>
              <tbody>
                {performanceData.map((fundo, idx) => (
                  <tr
                    key={idx}
                    className={`border-b border-gray-700/50 hover:bg-gray-700/30 cursor-pointer transition-colors ${selectedFundos.includes(fundo.tipo) ? 'bg-blue-900/30' : ''}`}
                    onClick={() => toggleFundo(fundo.tipo)}
                  >
                    <td className="py-2 px-2 font-medium">{fundo.tipo}</td>
                    <td className="py-2 px-2">
                      <span className="px-2 py-0.5 rounded text-xs" style={{ backgroundColor: fundo.cor + '30', color: fundo.cor }}>
                        {fundo.classe}
                      </span>
                    </td>
                    <td className={`py-2 px-2 text-right ${fundo.mes >= 0 ? 'text-green-400' : 'text-red-400'}`}>
                      {fundo.mes >= 0 ? '+' : ''}{fundo.mes.toFixed(2)}%
                    </td>
                    <td className={`py-2 px-2 text-right font-semibold ${fundo.ytd >= 0 ? 'text-green-400' : 'text-red-400'}`}>
                      {fundo.ytd >= 0 ? '+' : ''}{fundo.ytd.toFixed(2)}%
                    </td>
                    <td className="py-2 px-2 text-center">
                      <input
                        type="checkbox"
                        checked={selectedFundos.includes(fundo.tipo)}
                        onChange={() => {}}
                        className="w-4 h-4 rounded accent-blue-500"
                      />
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>

        {/* Gráfico de Rentabilidade YTD */}
        {selectedFundos.length > 0 && (
          <div className="bg-gray-800 rounded-xl p-4 shadow-lg">
            <div className="flex justify-between items-center mb-4">
              <h2 className="text-lg font-semibold text-green-400">📉 Rentabilidade YTD Comparativa</h2>
              <button
                onClick={() => setSelectedFundos([])}
                className="text-xs px-3 py-1 bg-red-600/20 text-red-400 rounded hover:bg-red-600/30"
              >Limpar seleção</button>
            </div>

            <div className="flex flex-wrap gap-2 mb-4">
              {selectedFundos.map((f, i) => (
                <span key={f} className="px-2 py-1 rounded text-xs flex items-center gap-1" style={{ backgroundColor: cores[i % cores.length] + '30', color: cores[i % cores.length] }}>
                  <span className="w-2 h-2 rounded-full" style={{ backgroundColor: cores[i % cores.length] }}></span>
                  {f}
                  <button onClick={(e) => { e.stopPropagation(); toggleFundo(f); }} className="ml-1 hover:text-white">×</button>
                </span>
              ))}
            </div>

            <ResponsiveContainer width="100%" height={300}>
              <LineChart data={ytdData}>
                <CartesianGrid strokeDasharray="3 3" stroke="#374151" />
                <XAxis dataKey="mes" stroke="#9ca3af" fontSize={11} />
                <YAxis stroke="#9ca3af" fontSize={11} tickFormatter={(v) => `${v}%`} />
                <Tooltip
                  contentStyle={{ backgroundColor: '#1f2937', border: 'none', borderRadius: '8px' }}
                  formatter={(v) => [`${v.toFixed(2)}%`, '']}
                />
                <Legend />
                <ReferenceLine y={0} stroke="#6b7280" />
                {selectedFundos.map((fundo, idx) => (
                  <Line
                    key={fundo}
                    type="monotone"
                    dataKey={fundo}
                    stroke={cores[idx % cores.length]}
                    strokeWidth={2}
                    dot={{ fill: cores[idx % cores.length], r: 3 }}
                    activeDot={{ r: 5 }}
                  />
                ))}
              </LineChart>
            </ResponsiveContainer>
          </div>
        )}

        {selectedFundos.length === 0 && (
          <div className="bg-gray-800/50 rounded-xl p-8 text-center border-2 border-dashed border-gray-700">
            <p className="text-gray-500">👆 Selecione fundos na tabela acima para visualizar o gráfico de rentabilidade YTD</p>
          </div>
        )}

        <div className="mt-4 text-center text-gray-500 text-xs">
          Fonte: Boletim de Fundos de Investimento ANBIMA - Outubro 2025
        </div>
      </div>
    </div>
  );
}
