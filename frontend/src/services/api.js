
const API_BASE = '/api';

export const fetchPrices = async (startDate, endDate) => {
    const params = new URLSearchParams();
    if (startDate) params.append('start_date', startDate);
    if (endDate) params.append('end_date', endDate);
    
    const response = await fetch(`${API_BASE}/prices?${params.toString()}`);
    if (!response.ok) throw new Error('Failed to fetch prices');
    return response.json();
};

export const fetchEvents = async () => {
    const response = await fetch(`${API_BASE}/events`);
    if (!response.ok) throw new Error('Failed to fetch events');
    return response.json();
};

export const fetchChangePoints = async () => {
    const response = await fetch(`${API_BASE}/change-points`);
    if (!response.ok) throw new Error('Failed to fetch change points');
    return response.json();
};
