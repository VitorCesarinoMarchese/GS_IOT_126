import { useCallback, useEffect, useMemo, useState } from 'react';

import { daysAgoISODate, todayISODate } from '../lib/formatters';
import type { CountSummary, Detection, MetricsSummary, Period } from '../lib/types';
import {
  fetchDetections,
  fetchLatestDetection,
  fetchMetricsSummary,
  fetchRiskSummary,
  fetchStatusSummary,
} from '../services/visionService';

export interface DashboardData {
  period: Period;
  setPeriod: (period: Period) => void;
  latest: Detection | null;
  detections: Detection[];
  riskSummary: CountSummary[];
  statusSummary: CountSummary[];
  metricsSummary: MetricsSummary | null;
  snapshotDetection: Detection | null;
  loading: boolean;
  error: string | null;
}

export function useDashboardData(): DashboardData {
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
      setError(err instanceof Error ? err.message : 'Não foi possível conectar à API da Mission Control.');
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

  return {
    period,
    setPeriod,
    latest,
    detections,
    riskSummary,
    statusSummary,
    metricsSummary,
    snapshotDetection,
    loading,
    error,
  };
}
