import React from 'react';
import { Lightbulb, ArrowUpRight, ArrowDownRight, Minus } from 'lucide-react';
import type { Allocation } from './PortfolioBuilder';

interface CIOViewProps {
  currentAllocations: Allocation[];
}

const CIOView: React.FC<CIOViewProps> = ({ currentAllocations }) => {
  // Mock CIO views
  const cioViews = [
    { assetClass: 'Equities', view: 'neutral', rationale: 'Global growth remains resilient, but valuations are stretched in certain sectors.' },
    { assetClass: 'Fixed Income', view: 'overweight', rationale: 'Yields remain attractive as central banks near the end of tightening cycles.' },
    { assetClass: 'Alternatives', view: 'overweight', rationale: 'Valuable diversifier amidst public market volatility; focus on private credit.' },
    { assetClass: 'Cash', view: 'underweight', rationale: 'High opportunity cost as peak rates have likely been reached.' }
  ];

  const getIcon = (view: string) => {
    switch (view) {
      case 'overweight':
        return <ArrowUpRight className="text-green-500 w-5 h-5" />;
      case 'underweight':
        return <ArrowDownRight className="text-red-500 w-5 h-5" />;
      default:
        return <Minus className="text-gray-500 w-5 h-5" />;
    }
  };

  const getBadgeColor = (view: string) => {
    switch (view) {
      case 'overweight':
        return 'bg-green-100 text-green-800';
      case 'underweight':
        return 'bg-red-100 text-red-800';
      default:
        return 'bg-gray-100 text-gray-800';
    }
  };

  // Very simple mock alignment logic
  const checkAlignment = () => {
    const equities = currentAllocations.find(a => a.name === 'Equities')?.value || 0;
    const fixedIncome = currentAllocations.find(a => a.name === 'Fixed Income')?.value || 0;

    if (fixedIncome > 35 && equities < 50) {
      return "Your portfolio is well-aligned with the CIO's preference for Fixed Income.";
    } else if (equities > 65) {
      return "Your portfolio is heavily skewed towards Equities, contrary to the neutral CIO view.";
    }
    return "Your portfolio represents a balanced approach relative to current CIO views.";
  };

  return (
    <div className="bg-white rounded-xl shadow-sm border border-gray-100 p-6">
      <div className="flex items-center justify-between mb-6">
        <div className="flex items-center gap-2">
          <Lightbulb className="text-blue-600 w-5 h-5" />
          <h2 className="text-xl font-semibold text-gray-800">UBS CIO View</h2>
        </div>
        <span className="text-xs font-medium bg-blue-100 text-blue-800 px-2 py-1 rounded-full">
          Monthly Update
        </span>
      </div>

      <div className="mb-6 p-4 bg-blue-50 border border-blue-100 rounded-lg">
        <h3 className="text-sm font-semibold text-blue-900 mb-1">Portfolio Alignment</h3>
        <p className="text-sm text-blue-800">
          {checkAlignment()}
        </p>
      </div>

      <div className="space-y-4">
        {cioViews.map((item, index) => (
          <div key={index} className="flex flex-col sm:flex-row sm:items-start gap-3 p-3 hover:bg-gray-50 rounded-lg transition-colors border border-transparent hover:border-gray-100">
            <div className="flex items-center gap-3 min-w-[140px]">
              {getIcon(item.view)}
              <span className="font-medium text-gray-900">{item.assetClass}</span>
            </div>
            <div className="flex-1">
              <div className="flex items-center gap-2 mb-1">
                <span className={`text-xs font-semibold px-2 py-0.5 rounded uppercase tracking-wider ${getBadgeColor(item.view)}`}>
                  {item.view}
                </span>
              </div>
              <p className="text-sm text-gray-600 leading-relaxed">
                {item.rationale}
              </p>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
};

export default CIOView;
