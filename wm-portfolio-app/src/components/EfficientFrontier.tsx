import React, { useMemo } from 'react';
import { Line, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, Scatter, ComposedChart } from 'recharts';
import { TrendingUp } from 'lucide-react';
import type { Allocation } from './PortfolioBuilder';

interface EfficientFrontierProps {
  currentAllocations: Allocation[];
}

const EfficientFrontier: React.FC<EfficientFrontierProps> = ({ currentAllocations }) => {
  // Generate a mock efficient frontier curve
  const frontierData = useMemo(() => {
    const data = [];
    for (let risk = 5; risk <= 25; risk += 1) {
      // Simple logarithmic curve for efficient frontier
      const return_val = 3 + 8 * Math.log(risk / 4);
      data.push({ risk, expectedReturn: Number(return_val.toFixed(2)) });
    }
    return data;
  }, []);

  // Calculate mock current portfolio position based on allocations
  const currentPortfolio = useMemo(() => {
    // Very simplified mock calculation
    let returnSum = 0;
    let riskSum = 0;

    currentAllocations.forEach(a => {
      const weight = a.value / 100;
      if (a.name === 'Equities') {
        returnSum += weight * 9.5;
        riskSum += weight * 16.0;
      } else if (a.name === 'Fixed Income') {
        returnSum += weight * 4.5;
        riskSum += weight * 6.0;
      } else if (a.name === 'Alternatives') {
        returnSum += weight * 7.0;
        riskSum += weight * 12.0;
      } else if (a.name === 'Cash') {
        returnSum += weight * 2.0;
        riskSum += weight * 0.5;
      }
    });

    // Add a slight inefficiency to make it fall below the frontier
    const inefficiency = 0.5;

    return [{
      risk: Number(riskSum.toFixed(2)),
      expectedReturn: Number(Math.max(0, returnSum - inefficiency).toFixed(2)),
      name: 'Your Portfolio'
    }];
  }, [currentAllocations]);

  return (
    <div className="bg-white rounded-xl shadow-sm border border-gray-100 p-6 h-full">
      <div className="flex items-center justify-between mb-6">
        <div className="flex items-center gap-2">
          <TrendingUp className="text-blue-600 w-5 h-5" />
          <h2 className="text-xl font-semibold text-gray-800">Efficient Frontier</h2>
        </div>
        <div className="text-sm text-gray-500">
          Risk vs Expected Return
        </div>
      </div>

      <div className="h-[300px] w-full">
        <ResponsiveContainer width="100%" height="100%">
          <ComposedChart
            margin={{ top: 20, right: 20, bottom: 20, left: 20 }}
          >
            <CartesianGrid strokeDasharray="3 3" opacity={0.3} />
            <XAxis
              dataKey="risk"
              type="number"
              domain={[0, 30]}
              name="Risk (Volatility %)"
              label={{ value: 'Risk (Volatility %)', position: 'insideBottom', offset: -10 }}
            />
            <YAxis
              dataKey="expectedReturn"
              type="number"
              domain={[0, 15]}
              name="Expected Return (%)"
              label={{ value: 'Expected Return (%)', angle: -90, position: 'insideLeft' }}
            />
            <Tooltip cursor={{ strokeDasharray: '3 3' }} />

            {/* The Efficient Frontier Curve */}
            <Scatter
              data={frontierData}
              line={{ stroke: '#2563eb', strokeWidth: 2 }}
              shape={() => null}
              name="Efficient Frontier"
              legendType="line"
            />

            {/* Current Portfolio Position */}
            <Scatter
              data={currentPortfolio}
              fill="#ef4444"
              name="Your Portfolio"
              shape="circle"
              legendType="circle"
            />
          </ComposedChart>
        </ResponsiveContainer>
      </div>

      <div className="mt-4 text-sm text-gray-600 flex justify-center gap-6">
        <div className="flex items-center gap-2">
          <div className="w-3 h-0.5 bg-blue-600"></div>
          <span>Efficient Frontier</span>
        </div>
        <div className="flex items-center gap-2">
          <div className="w-3 h-3 rounded-full bg-red-500"></div>
          <span>Your Current Portfolio</span>
        </div>
      </div>
    </div>
  );
};

export default EfficientFrontier;
