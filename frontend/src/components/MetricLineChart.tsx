import { Line, LineChart, ResponsiveContainer, Tooltip, XAxis, YAxis } from 'recharts';

import { formatDateTime } from '../lib/formatters';
import type { Detection } from '../lib/types';
import { Card, CardContent, CardHeader, CardTitle } from './ui/card';

interface Props {
  title: string;
  dataKey: keyof Detection;
  detections: Detection[];
  color: string;
  unit?: string;
}

export function MetricLineChart({ title, dataKey, detections, color, unit = '' }: Props) {
  const data = detections
    .slice()
    .reverse()
    .map((detection) => ({
      capturedAt: detection.createdAt,
      label: formatDateTime(detection.createdAt),
      value: Number(detection[dataKey] ?? 0),
    }));

  return (
    <Card>
      <CardHeader>
        <CardTitle>{title}</CardTitle>
      </CardHeader>
      <CardContent>
        {data.length === 0 ? (
          <p className="text-sm text-slate-400">No chart telemetry for this period.</p>
        ) : (
          <div className="h-64">
            <ResponsiveContainer width="100%" height="100%">
              <LineChart data={data} margin={{ top: 10, right: 16, bottom: 10, left: 0 }}>
                <XAxis dataKey="label" hide />
                <YAxis stroke="#94a3b8" width={42} />
                <Tooltip
                  contentStyle={{ background: '#0f172a', border: '1px solid #334155', borderRadius: '0.75rem' }}
                  formatter={(value) => [`${value}${unit}`, title]}
                  labelFormatter={(_, payload) => payload?.[0]?.payload?.label ?? ''}
                />
                <Line type="monotone" dataKey="value" stroke={color} strokeWidth={2} dot={false} />
              </LineChart>
            </ResponsiveContainer>
          </div>
        )}
      </CardContent>
    </Card>
  );
}
