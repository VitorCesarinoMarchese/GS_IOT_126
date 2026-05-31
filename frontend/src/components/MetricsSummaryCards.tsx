import { formatMetric } from '../lib/formatters';
import type { MetricsSummary } from '../lib/types';
import { Card, CardContent, CardHeader, CardTitle } from './ui/card';

export function MetricsSummaryCards({ summary }: { summary: MetricsSummary | null }) {
  const items = [
    ['Avg Fire Score', summary?.averageFireScore],
    ['Avg Smoke Score', summary?.averageSmokeScore],
    ['Avg Red/Orange', summary?.averageRedOrangeRatio],
    ['Avg Brightness', summary?.averageBrightness],
    ['Avg Contrast', summary?.averageContrast],
    ['Avg Blur Score', summary?.averageBlurScore],
    ['Avg Edge Density', summary?.averageEdgeDensity],
  ] as const;

  return (
    <Card>
      <CardHeader>
        <CardTitle>Fire Safety Telemetry Averages</CardTitle>
      </CardHeader>
      <CardContent>
        {!summary || summary.count === 0 ? (
          <p className="text-sm text-slate-400">Sem métricas disponíveis para o período selecionado da missão.</p>
        ) : (
          <div className="grid gap-3 sm:grid-cols-2 xl:grid-cols-4">
            {items.map(([label, value]) => (
              <div key={label} className="rounded-lg border border-slate-800 bg-slate-950/60 p-3">
                <p className="text-xs uppercase tracking-widest text-slate-500">{label}</p>
                <p className="mt-1 text-xl font-semibold text-white">{formatMetric(value, label.includes('Density') || label.includes('Orange') ? 3 : 1)}</p>
              </div>
            ))}
          </div>
        )}
      </CardContent>
    </Card>
  );
}
