import type { ReactNode } from 'react';
import { Activity, Flame, Gauge, ShieldAlert } from 'lucide-react';

import { formatHazardStatus, formatMetric, formatPercent } from '../lib/formatters';
import type { Detection } from '../lib/types';
import { RiskBadge } from './RiskBadge';
import { Card, CardContent, CardHeader, CardTitle } from './ui/card';

interface Props {
  detection: Detection | null;
}

export function LatestDetectionCards({ detection }: Props) {
  if (!detection) {
    return (
      <Card>
        <CardHeader>
          <CardTitle>Latest Hazard Detection</CardTitle>
        </CardHeader>
        <CardContent>
          <p className="text-slate-300">Aguardando o primeiro scan de fogo e fumaça.</p>
        </CardContent>
      </Card>
    );
  }

  return (
    <section className="grid gap-4 md:grid-cols-2 xl:grid-cols-4" aria-label="Latest Hazard Detection">
      <TelemetryCard
        title="Latest Hazard Detection"
        icon={<Flame className="h-5 w-5" />}
        value={formatHazardStatus(detection.hazardStatus)}
        detail={`Provider: ${detection.modelProvider}`}
      />
      <Card>
        <CardHeader>
          <CardTitle className="flex items-center gap-2"><ShieldAlert className="h-5 w-5" /> Fire Risk Level</CardTitle>
        </CardHeader>
        <CardContent className="space-y-3">
          <RiskBadge level={detection.riskLevel} />
          <p className="text-sm text-slate-400">Prioridade do monitor de segurança do habitat.</p>
        </CardContent>
      </Card>
      <TelemetryCard
        title="Roboflow Confidence"
        icon={<Activity className="h-5 w-5" />}
        value={formatPercent(detection.confidence)}
        detail="AI fire and smoke classifier"
      />
      <TelemetryCard
        title="Fire Score"
        icon={<Gauge className="h-5 w-5" />}
        value={formatMetric(detection.fireScore)}
        detail={`Smoke ${formatMetric(detection.smokeScore)} / Red-orange ${formatMetric(detection.redOrangeRatio, 3)}`}
      />
    </section>
  );
}

function TelemetryCard({ title, icon, value, detail }: { title: string; icon: ReactNode; value: string; detail: string }) {
  return (
    <Card>
      <CardHeader>
        <CardTitle className="flex items-center gap-2">{icon} {title}</CardTitle>
      </CardHeader>
      <CardContent>
        <div className="text-3xl font-semibold text-white">{value}</div>
        <p className="mt-2 text-sm text-slate-400">{detail}</p>
      </CardContent>
    </Card>
  );
}
