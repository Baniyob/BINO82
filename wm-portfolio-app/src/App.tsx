import { useState } from 'react';
import MyWay from './components/MyWay';
import PortfolioBuilder from './components/PortfolioBuilder';
import type { Allocation } from './components/PortfolioBuilder';
import EfficientFrontier from './components/EfficientFrontier';
import CIOView from './components/CIOView';

function App() {
  const [allocations, setAllocations] = useState<Allocation[]>([
    { id: 'eq', name: 'Equities', value: 60, color: '#3b82f6' }, // blue-500
    { id: 'fi', name: 'Fixed Income', value: 30, color: '#10b981' }, // green-500
    { id: 'alt', name: 'Alternatives', value: 5, color: '#8b5cf6' }, // purple-500
    { id: 'cash', name: 'Cash', value: 5, color: '#9ca3af' }, // gray-400
  ]);

  return (
    <div className="min-h-screen bg-gray-50 font-sans text-gray-900">
      {/* Header */}
      <header className="bg-white border-b border-gray-200 sticky top-0 z-10 shadow-sm">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex justify-between items-center h-16">
            <div className="flex items-center gap-2">
              <div className="w-8 h-8 bg-red-600 rounded-sm flex items-center justify-center font-bold text-white tracking-tighter">
                UBS
              </div>
              <span className="font-semibold text-xl tracking-tight">Wealth Management</span>
            </div>
            <div className="flex items-center gap-4 text-sm font-medium text-gray-600">
              <span className="hidden md:inline-block">Portfolio Architect</span>
              <div className="w-8 h-8 bg-gray-200 rounded-full flex items-center justify-center">
                JD
              </div>
            </div>
          </div>
        </div>
      </header>

      {/* Main Content */}
      <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        <div className="grid grid-cols-1 lg:grid-cols-12 gap-8">

          {/* Left Column (My Way & Builders) */}
          <div className="lg:col-span-5 space-y-8">
            <MyWay />
            <PortfolioBuilder allocations={allocations} setAllocations={setAllocations} />
          </div>

          {/* Right Column (Analytics & Views) */}
          <div className="lg:col-span-7 space-y-8">
            <EfficientFrontier currentAllocations={allocations} />
            <CIOView currentAllocations={allocations} />
          </div>

        </div>
      </main>

      <footer className="bg-white border-t border-gray-200 py-8 mt-12">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 text-center text-sm text-gray-500">
          <p>This is a simulated application for demonstration purposes.</p>
          <p className="mt-2">&copy; {new Date().getFullYear()} Wealth Management Mock App. All rights reserved.</p>
        </div>
      </footer>
    </div>
  );
}

export default App;
