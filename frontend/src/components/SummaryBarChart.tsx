import { Bar, BarChart, ResponsiveContainer, Tooltip, XAxis, YAxis } from 'recharts';

import type { CountSummary } from '../lib/types';
import { Card, CardContent, CardHeader, CardTitle } from './ui/card';

interface Props {
  title: string;
  data: CountSummary[];
  color: string;
}

export function SummaryBarChart({ title, data, color }: Props) {
  return (
    <Card>
      <CardHeader>
        <CardTitle>{title}</CardTitle>
      </CardHeader>
      <CardContent>
        {data.length === 0 ? (
          <p className="text-sm text-slate-400">No summary data available.</p>
        ) : (
          <div className="h-64">
            <ResponsiveContainer width="100%" height="100%">
              <BarChart data={data} margin={{ top: 10, right: 16, bottom: 20, left: 0 }}>
                <XAxis dataKey="key" stroke="#94a3b8" tick={{ fontSize: 11 }} />
                <YAxis allowDecimals={false} stroke="#94a3b8" width={36} />
                <Tooltip contentStyle={{ background: '#0f172a', border: '1px solid #334155', borderRadius: '0.75rem' }} />
                <Bar dataKey="count" fill={color} radius={[6, 6, 0, 0]} />
              </BarChart>
            </ResponsiveContainer>
          </div>
        )}
      </CardContent>
    </Card>
  );
}
