"use client";

import { useState } from 'react';

export default function HomePage() {
  const [source, setSource] = useState('Delhi');
  const [destination, setDestination] = useState('Jaipur');
  const [result, setResult] = useState<null | { distance_km: number; recommended_stops: Array<{ station_name: string; arrival_battery: number; estimated_charging_minutes: number; charge_to_percentage: number }> }>(null);

  async function handleSubmit() {
    const response = await fetch('http://127.0.0.1:8000/trip-plan', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        source,
        destination,
        vehicle_id: 1,
        battery_percentage: 90,
      }),
    });
    const data = await response.json();
    setResult(data);
  }

  return (
    <main className="mx-auto flex min-h-screen max-w-5xl flex-col gap-8 px-6 py-10">
      <section className="rounded-2xl border border-slate-800 bg-slate-900/70 p-8 shadow-2xl">
        <h1 className="text-4xl font-semibold">EV Trip Planner</h1>
        <p className="mt-3 max-w-2xl text-slate-400">Plan long-distance EV routes with practical charging suggestions.</p>
      </section>

      <section className="grid gap-6 lg:grid-cols-[1.1fr_0.9fr]">
        <div className="rounded-2xl border border-slate-800 bg-slate-900/70 p-8">
          <div className="grid gap-4">
            <label className="grid gap-2">
              <span>Source</span>
              <input className="rounded-lg border border-slate-700 bg-slate-950 px-3 py-2" value={source} onChange={(e) => setSource(e.target.value)} />
            </label>
            <label className="grid gap-2">
              <span>Destination</span>
              <input className="rounded-lg border border-slate-700 bg-slate-950 px-3 py-2" value={destination} onChange={(e) => setDestination(e.target.value)} />
            </label>
            <button className="rounded-lg bg-emerald-500 px-4 py-2 font-medium text-slate-950" onClick={handleSubmit}>Plan trip</button>
          </div>
        </div>

        <div className="rounded-2xl border border-slate-800 bg-slate-900/70 p-8">
          <h2 className="text-xl font-semibold">Trip plan</h2>
          {result ? (
            <div className="mt-4 space-y-4">
              <p>Distance: {result.distance_km} km</p>
              {result.recommended_stops.length === 0 ? (
                <p className="text-slate-400">No stops needed for this route.</p>
              ) : (
                result.recommended_stops.map((stop, index) => (
                  <div key={index} className="rounded-xl border border-slate-800 p-4">
                    <p className="font-medium">Stop {index + 1}: {stop.station_name}</p>
                    <p className="text-sm text-slate-400">Arrival battery: {stop.arrival_battery}%</p>
                    <p className="text-sm text-slate-400">Charge to: {stop.charge_to_percentage}%</p>
                    <p className="text-sm text-slate-400">Estimated charging: {stop.estimated_charging_minutes} min</p>
                  </div>
                ))
              )}
            </div>
          ) : (
            <p className="mt-4 text-slate-400">Enter a route to see recommendations.</p>
          )}
        </div>
      </section>
    </main>
  );
}
