import React from 'react';
import { PieChart } from 'lucide-react';

export type Allocation = {
  id: string;
  name: string;
  value: number;
  color: string;
};

interface PortfolioBuilderProps {
  allocations: Allocation[];
  setAllocations: React.Dispatch<React.SetStateAction<Allocation[]>>;
}

const PortfolioBuilder: React.FC<PortfolioBuilderProps> = ({ allocations, setAllocations }) => {
  const handleSliderChange = (id: string, newValue: number) => {
    // Find the current item
    const currentItem = allocations.find(a => a.id === id);
    if (!currentItem) return;

    const diff = newValue - currentItem.value;

    // We only adjust if there's room to maneuver with other assets
    const remainingToAdjust = diff;

    const newAllocations = [...allocations];
    const currentIndex = newAllocations.findIndex(a => a.id === id);

    newAllocations[currentIndex] = { ...currentItem, value: newValue };

    // Simple redistribution: take from/give to other categories proportionally
    const otherAssets = newAllocations.filter(a => a.id !== id);
    const totalOther = otherAssets.reduce((sum, a) => sum + a.value, 0);

    if (totalOther > 0) {
      for (let i = 0; i < newAllocations.length; i++) {
        if (newAllocations[i].id !== id) {
          const ratio = newAllocations[i].value / totalOther;
          const adjustment = remainingToAdjust * ratio;
          newAllocations[i].value = Math.max(0, newAllocations[i].value - adjustment);
        }
      }
    }

    // Normalize to ensure exact 100%
    const total = newAllocations.reduce((sum, a) => sum + a.value, 0);
    const normalized = newAllocations.map(a => ({
      ...a,
      value: Number(((a.value / total) * 100).toFixed(1))
    }));

    setAllocations(normalized);
  };

  const totalAllocation = allocations.reduce((sum, a) => sum + a.value, 0);

  return (
    <div className="bg-white rounded-xl shadow-sm border border-gray-100 p-6">
      <div className="flex items-center gap-2 mb-6">
        <PieChart className="text-blue-600 w-5 h-5" />
        <h2 className="text-xl font-semibold text-gray-800">Portfolio Construction</h2>
      </div>

      <div className="space-y-6">
        {allocations.map((asset) => (
          <div key={asset.id} className="space-y-2">
            <div className="flex justify-between text-sm font-medium">
              <span className="flex items-center gap-2">
                <span className="w-3 h-3 rounded-full" style={{ backgroundColor: asset.color }}></span>
                {asset.name}
              </span>
              <span>{asset.value.toFixed(1)}%</span>
            </div>
            <input
              type="range"
              min="0"
              max="100"
              step="0.5"
              value={asset.value}
              onChange={(e) => handleSliderChange(asset.id, parseFloat(e.target.value))}
              className="w-full h-2 bg-gray-200 rounded-lg appearance-none cursor-pointer accent-blue-600"
            />
          </div>
        ))}
      </div>

      <div className="mt-8 pt-4 border-t border-gray-100">
        <div className="flex justify-between items-center">
          <span className="font-semibold text-gray-700">Total Allocation</span>
          <span className={`font-bold ${Math.abs(totalAllocation - 100) > 0.5 ? 'text-red-500' : 'text-green-600'}`}>
            {totalAllocation.toFixed(1)}%
          </span>
        </div>
      </div>

      <div className="mt-4 flex h-4 rounded-full overflow-hidden">
        {allocations.map(asset => (
          <div
            key={asset.id}
            style={{ width: `${asset.value}%`, backgroundColor: asset.color }}
            title={`${asset.name}: ${asset.value.toFixed(1)}%`}
          />
        ))}
      </div>
    </div>
  );
};

export default PortfolioBuilder;
