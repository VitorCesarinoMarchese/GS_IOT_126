import type { CountSummary } from '../lib/types';
import { SummaryBarChart } from './SummaryBarChart';

export function StatusSummaryChart({ data }: { data: CountSummary[] }) {
  return <SummaryBarChart title="Visibility Status Summary" data={data} color="#22d3ee" />;
}
