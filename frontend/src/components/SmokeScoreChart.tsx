import type { Detection } from '../lib/types';
import { MetricLineChart } from './MetricLineChart';

export function SmokeScoreChart({ detections }: { detections: Detection[] }) {
  return <MetricLineChart title="Smoke Score History" dataKey="smokeScore" detections={detections} color="#94a3b8" />;
}
