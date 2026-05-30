import type { Detection } from '../lib/types';
import { MetricLineChart } from './MetricLineChart';

export function ConfidenceChart({ detections }: { detections: Detection[] }) {
  return <MetricLineChart title="Roboflow Confidence History" dataKey="confidence" detections={detections} color="#22c55e" />;
}
