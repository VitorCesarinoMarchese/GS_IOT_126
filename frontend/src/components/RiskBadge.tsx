import type { RiskLevel } from '../lib/types';

const styles: Record<RiskLevel, string> = {
  low: 'bg-green-500 text-slate-950',
  medium: 'bg-amber-400 text-slate-950',
  high: 'bg-red-500 text-white',
};

export function RiskBadge({ level }: { level: RiskLevel }) {
  return (
    <span className={`inline-flex rounded-full px-3 py-1 text-xs font-bold uppercase tracking-widest ${styles[level]}`}>
      {level}
    </span>
  );
}
