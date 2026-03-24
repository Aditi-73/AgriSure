import { useState } from 'react';

const advisory = {
  fertilizer: [
    'Apply basal NPK according to soil report and split nitrogen in 3 doses.',
    'Add organic compost before sowing for better water retention.',
  ],
  irrigation: [
    'Irrigate early morning and avoid overwatering in humid weeks.',
    'During flowering, keep moisture consistent and monitor rainfall updates.',
  ],
  pest_control: [
    'Use pheromone traps and weekly scouting to detect early infestation.',
    'Spray targeted pesticide only when threshold levels are reached.',
  ],
};

export const SmartAdvisoryPage = () => {
  const [crop, setCrop] = useState('rice');
  return (
    <div className="space-y-6">
      <div className="card p-5 flex flex-wrap items-center gap-3">
        <h2 className="font-serif text-2xl text-field">Smart Farming Advisory</h2>
        <input className="input max-w-xs" value={crop} onChange={(e) => setCrop(e.target.value)} placeholder="Crop name" />
      </div>
      <div className="grid gap-4 md:grid-cols-3">
        <div className="card p-4"><h3 className="font-semibold text-field">Fertilizer Plan for {crop}</h3><ul className="mt-2 list-disc pl-5 text-sm">{advisory.fertilizer.map((i) => <li key={i}>{i}</li>)}</ul></div>
        <div className="card p-4"><h3 className="font-semibold text-field">Irrigation Schedule</h3><ul className="mt-2 list-disc pl-5 text-sm">{advisory.irrigation.map((i) => <li key={i}>{i}</li>)}</ul></div>
        <div className="card p-4"><h3 className="font-semibold text-field">Pest Control</h3><ul className="mt-2 list-disc pl-5 text-sm">{advisory.pest_control.map((i) => <li key={i}>{i}</li>)}</ul></div>
      </div>
    </div>
  );
};
