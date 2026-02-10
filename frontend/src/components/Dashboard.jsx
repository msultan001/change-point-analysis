import React, { useEffect, useState } from 'react';
import { fetchPrices, fetchEvents, fetchChangePoints } from '../services/api';
import PriceChart from './PriceChart';

const Dashboard = () => {
    const [prices, setPrices] = useState([]);
    const [events, setEvents] = useState([]);
    const [changePoints, setChangePoints] = useState([]);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState(null);

    useEffect(() => {
        const loadData = async () => {
            try {
                const [pricesData, eventsData, cpData] = await Promise.all([
                    fetchPrices(),
                    fetchEvents(),
                    fetchChangePoints()
                ]);
                setPrices(pricesData);
                setEvents(eventsData);
                setChangePoints(cpData);
            } catch (err) {
                setError(err.message);
            } finally {
                setLoading(false);
            }
        };
        loadData();
    }, []);

    if (loading) return <div className="p-4">Loading dashboard data...</div>;
    if (error) return <div className="p-4 text-red-500">Error: {error}</div>;

    return (
        <div className="container mx-auto p-4">
            <h1 className="text-3xl font-bold mb-6 text-gray-800">Brent Oil Price Change Point Analysis</h1>
            
            <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
                {/* Main Chart Area */}
                <div className="lg:col-span-2 bg-white p-4 rounded-lg shadow-md">
                    <PriceChart prices={prices} changePoints={changePoints} events={events} />
                </div>
                
                {/* Stats & Events Panel */}
                <div className="space-y-6">
                    {/* Change Points Summary */}
                    <div className="bg-white p-4 rounded-lg shadow-md">
                        <h2 className="text-xl font-semibold mb-4 text-blue-600">Identified Change Points</h2>
                        <div className="space-y-3">
                            {changePoints.map((cp, idx) => (
                                <div key={idx} className="border-l-4 border-blue-500 pl-3">
                                    <div className="font-medium">{cp.date}</div>
                                    <div className="text-sm text-gray-600">{cp.description}</div>
                                    <div className="text-xs text-gray-500 mt-1">
                                        Price Shift: ${cp.mean_price_before} → ${cp.mean_price_after}
                                    </div>
                                </div>
                            ))}
                        </div>
                    </div>

                    {/* Key Events Sample */}
                    <div className="bg-white p-4 rounded-lg shadow-md max-h-96 overflow-y-auto">
                        <h2 className="text-xl font-semibold mb-4 text-purple-600">Key Contextual Events</h2>
                        <div className="space-y-3">
                             {events.slice(0, 10).map((evt, idx) => (
                                <div key={idx} className="border-b border-gray-100 pb-2 last:border-0">
                                    <div className="font-medium text-sm">{evt.Date}: {evt.Event}</div>
                                    <div className="text-xs text-gray-500">{evt.Type}</div>
                                </div>
                             ))}
                        </div>
                    </div>
                </div>
            </div>
        </div>
    );
};

export default Dashboard;
