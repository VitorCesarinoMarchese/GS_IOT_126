import type { Detection } from '../lib/types';
import { MetricLineChart } from './MetricLineChart';

export function ContrastChart({ detections }: { detections: Detection[] }) {
  return <MetricLineChart title="Contrast History" dataKey="contrast" detections={detections} color="#a78bfa" />;
}
