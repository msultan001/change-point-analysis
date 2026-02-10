import React, { useMemo } from 'react';
import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  Title,
  Tooltip,
  Legend,
  TimeScale
} from 'chart.js';
import { Line } from 'react-chartjs-2';
import 'chartjs-adapter-date-fns';

ChartJS.register(
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  Title,
  Tooltip,
  Legend,
  TimeScale
);

const PriceChart = ({ prices, changePoints, events }) => {
    const chartData = useMemo(() => {
        return {
            datasets: [
                {
                    label: 'Brent Oil Price (USD)',
                    data: prices.map(p => ({ x: p.Date, y: p.Price })),
                    borderColor: 'rgb(53, 162, 235)',
                    backgroundColor: 'rgba(53, 162, 235, 0.5)',
                    pointRadius: 0,
                    borderWidth: 1.5,
                    tension: 0.1
                }
            ]
        };
    }, [prices]);

    const options = {
        responsive: true,
        plugins: {
            legend: {
                position: 'top',
            },
            title: {
                display: true,
                text: 'Brent Crude Oil Prices & Change Points',
            },
            annotation: {
                // Annotations could be added here if we installed chartjs-plugin-annotation
                // For now we might just implement basic chart
            }
        },
        scales: {
            x: {
                type: 'time',
                time: {
                    unit: 'year'
                },
                title: {
                    display: true,
                    text: 'Date'
                }
            },
            y: {
                title: {
                    display: true,
                    text: 'Price (USD)'
                }
            }
        }
    };

    return <Line options={options} data={chartData} />;
};

export default PriceChart;
