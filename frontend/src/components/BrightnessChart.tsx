import type { Detection } from '../lib/types';
import { MetricLineChart } from './MetricLineChart';

export function BrightnessChart({ detections }: { detections: Detection[] }) {
  return <MetricLineChart title="Brightness History" dataKey="brightness" detections={detections} color="#22d3ee" />;
}
