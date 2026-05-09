import React, { useState } from 'react';
import { Target, PenLine, Check } from 'lucide-react';

const MyWay: React.FC = () => {
  const [isEditing, setIsEditing] = useState(false);
  const [statement, setStatement] = useState(
    "My wealth is meant to provide security for my family, enable philanthropic goals in education, and ensure a comfortable retirement while preserving capital for the next generation."
  );

  return (
    <div className="bg-white rounded-xl shadow-sm border border-gray-100 p-6">
      <div className="flex items-center justify-between mb-4">
        <div className="flex items-center gap-2">
          <Target className="text-blue-600 w-5 h-5" />
          <h2 className="text-xl font-semibold text-gray-800">My Way Statement</h2>
        </div>
        <button
          onClick={() => setIsEditing(!isEditing)}
          className="text-gray-500 hover:text-blue-600 transition-colors"
        >
          {isEditing ? <Check className="w-5 h-5" /> : <PenLine className="w-5 h-5" />}
        </button>
      </div>

      {isEditing ? (
        <textarea
          value={statement}
          onChange={(e) => setStatement(e.target.value)}
          className="w-full h-32 p-3 border border-gray-200 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent outline-none resize-none"
          placeholder="Define your wealth goals, risk tolerance, and values..."
        />
      ) : (
        <div className="p-4 bg-gray-50 rounded-lg text-gray-700 italic border-l-4 border-blue-500">
          "{statement}"
        </div>
      )}

      <p className="text-sm text-gray-500 mt-4">
        Your portfolio is constructed to align with these core principles and objectives.
      </p>
    </div>
  );
};

export default MyWay;
