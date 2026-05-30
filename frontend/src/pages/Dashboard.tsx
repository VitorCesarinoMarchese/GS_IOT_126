import { useCallback, useEffect, useMemo, useState } from 'react';
import { MoonStar } from 'lucide-react';

import { BrightnessChart } from '../components/BrightnessChart';
import { ConfidenceChart } from '../components/ConfidenceChart';
import { ContrastChart } from '../components/ContrastChart';
import { DetectionTable } from '../components/DetectionTable';
import { DustScoreChart } from '../components/DustScoreChart';
import { LatestDetectionCards } from '../components/LatestDetectionCards';
import { MetricsSummaryCards } from '../components/MetricsSummaryCards';
import { PeriodFilter } from '../components/PeriodFilter';
import { RiskSummaryChart } from '../components/RiskSummaryChart';
import { SnapshotPreview } from '../components/SnapshotPreview';
import { StatusSummaryChart } from '../components/StatusSummaryChart';
import { Alert } from '../components/ui/alert';
import { daysAgoISODate, todayISODate } from '../lib/formatters';
import type { CountSummary, Detection, MetricsSummary, Period } from '../lib/types';
import {
  fetchDetections,
  fetchLatestDetection,
  fetchMetricsSummary,
  fetchRiskSummary,
  fetchStatusSummary,
} from '../services/visionService';

export function Dashboard() {
  const [period, setPeriod] = useState<Period>({ from: daysAgoISODate(7), to: todayISODate() });
  const [latest, setLatest] = useState<Detection | null>(null);
  const [detections, setDetections] = useState<Detection[]>([]);
  const [riskSummary, setRiskSummary] = useState<CountSummary[]>([]);
  const [statusSummary, setStatusSummary] = useState<CountSummary[]>([]);
  const [metricsSummary, setMetricsSummary] = useState<MetricsSummary | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  const loadDashboard = useCallback(async (selectedPeriod: Period) => {
    setLoading(true);
    setError(null);
    try {
      const [latestDetection, detectionRows, riskRows, statusRows, metrics] = await Promise.all([
        fetchLatestDetection(),
        fetchDetections(selectedPeriod),
        fetchRiskSummary(selectedPeriod),
        fetchStatusSummary(selectedPeriod),
        fetchMetricsSummary(selectedPeriod),
      ]);
      setLatest(latestDetection);
      setDetections(detectionRows);
      setRiskSummary(riskRows);
      setStatusSummary(statusRows);
      setMetricsSummary(metrics);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Unable to reach Mission Control API.');
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    void loadDashboard(period);
  }, [loadDashboard, period]);

  const snapshotDetection = useMemo(
    () => (latest?.imagePath ? latest : detections.find((detection) => detection.riskLevel === 'high' && detection.imagePath) ?? null),
    [latest, detections],
  );

  return (
    <main className="mx-auto flex max-w-7xl flex-col gap-6 px-4 py-6 sm:px-6 lg:px-8">
      <header className="flex flex-col gap-4 rounded-2xl border border-cyan-300/20 bg-slate-950/70 p-6 shadow-2xl shadow-cyan-950/30 lg:flex-row lg:items-center lg:justify-between">
        <div>
          <div className="flex items-center gap-3 text-cyan-200">
            <MoonStar className="h-8 w-8" />
            <span className="text-sm font-semibold uppercase tracking-[0.35em]">LunarDust Detector</span>
          </div>
          <h1 className="mt-3 text-3xl font-bold text-white sm:text-4xl">Mission Control Dashboard</h1>
          <p className="mt-2 max-w-3xl text-slate-300">
            Habitat safety monitor for dust, smoke, low visibility, and environmental vision scans in isolated or extreme operations.
          </p>
        </div>
        <PeriodFilter from={period.from} to={period.to} onApply={setPeriod} />
      </header>

      {error && <Alert className="border-red-400/50 bg-red-500/10 text-red-100">Mission Control API error: {error}</Alert>}
      {loading && <Alert>Synchronizing environmental telemetry...</Alert>}
      {latest?.riskLevel === 'high' && <Alert className="border-red-400/50 bg-red-500/10 text-red-100">Critical Visibility Alert: high risk conditions detected by LunarDust Detector.</Alert>}

      <LatestDetectionCards detection={latest} />
      <MetricsSummaryCards summary={metricsSummary} />

      <section className="grid gap-4 xl:grid-cols-2">
        <DustScoreChart detections={detections} />
        <BrightnessChart detections={detections} />
        <ContrastChart detections={detections} />
        <ConfidenceChart detections={detections} />
      </section>

      <section className="grid gap-4 xl:grid-cols-2">
        <RiskSummaryChart data={riskSummary} />
        <StatusSummaryChart data={statusSummary} />
      </section>

      <section className="grid gap-4 xl:grid-cols-[1fr_22rem]">
        <DetectionTable detections={detections} />
        <SnapshotPreview detection={snapshotDetection} />
      </section>
    </main>
  );
}
