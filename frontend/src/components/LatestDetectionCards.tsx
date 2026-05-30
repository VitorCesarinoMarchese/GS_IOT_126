import type { ReactNode } from 'react';
import { Activity, Gauge, Radar, ShieldAlert } from 'lucide-react';

import { formatMetric, formatPercent, formatVisibility } from '../lib/formatters';
import type { Detection } from '../lib/types';
import { Card, CardContent, CardHeader, CardTitle } from './ui/card';
import { RiskBadge } from './RiskBadge';

interface Props {
  detection: Detection | null;
}

export function LatestDetectionCards({ detection }: Props) {
  if (!detection) {
    return (
      <Card>
        <CardHeader>
          <CardTitle>Latest Detection</CardTitle>
        </CardHeader>
        <CardContent>
          <p className="text-slate-300">Awaiting first environmental vision scan.</p>
        </CardContent>
      </Card>
    );
  }

  return (
    <section className="grid gap-4 md:grid-cols-2 xl:grid-cols-4" aria-label="Latest Detection">
      <TelemetryCard
        title="Latest Detection"
        icon={<Radar className="h-5 w-5" />}
        value={formatVisibility(detection.visibilityStatus)}
        detail={`Provider: ${detection.modelProvider}`}
      />
      <Card>
        <CardHeader>
          <CardTitle className="flex items-center gap-2"><ShieldAlert className="h-5 w-5" /> Dust Risk Level</CardTitle>
        </CardHeader>
        <CardContent className="space-y-3">
          <RiskBadge level={detection.riskLevel} />
          <p className="text-sm text-slate-400">Habitat safety monitor priority.</p>
        </CardContent>
      </Card>
      <TelemetryCard
        title="Roboflow Confidence"
        icon={<Activity className="h-5 w-5" />}
        value={formatPercent(detection.confidence)}
        detail="AI visibility classifier"
      />
      <TelemetryCard
        title="Dust Score"
        icon={<Gauge className="h-5 w-5" />}
        value={formatMetric(detection.dustScore)}
        detail={`Brightness ${formatMetric(detection.brightness)} / Contrast ${formatMetric(detection.contrast)}`}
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
