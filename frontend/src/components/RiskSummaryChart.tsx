import type { CountSummary } from '../lib/types';
import { SummaryBarChart } from './SummaryBarChart';

export function RiskSummaryChart({ data }: { data: CountSummary[] }) {
  return <SummaryBarChart title="Risk Summary by Level" data={data} color="#f59e0b" />;
}
