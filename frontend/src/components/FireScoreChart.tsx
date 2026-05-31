import type { Detection } from '../lib/types';
import { MetricLineChart } from './MetricLineChart';

export function FireScoreChart({ detections }: { detections: Detection[] }) {
  return <MetricLineChart title="Fire Score History" dataKey="fireScore" detections={detections} color="#ef4444" />;
}
