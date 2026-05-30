import type { Detection } from '../lib/types';
import { MetricLineChart } from './MetricLineChart';

export function DustScoreChart({ detections }: { detections: Detection[] }) {
  return <MetricLineChart title="Dust Score History" dataKey="dustScore" detections={detections} color="#f59e0b" />;
}
