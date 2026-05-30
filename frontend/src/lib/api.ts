import type { ApiResponse, CountSummary, Detection, MetricsSummary, Period } from './types';

export const API_BASE_URL = import.meta.env.VITE_API_BASE_URL ?? 'http://localhost:8080';

export async function fetchLatestDetection(): Promise<Detection | null> {
  const response = await fetch(`${API_BASE_URL}/api/vision/detections/latest`);
  if (response.status === 404) {
    return null;
  }
  return unwrap<Detection>(response);
}

export async function fetchDetections(period: Period): Promise<Detection[]> {
  return unwrap<Detection[]>(await fetch(`${API_BASE_URL}/api/vision/detections${periodQuery(period)}`));
}

export async function fetchRiskSummary(period: Period): Promise<CountSummary[]> {
  return unwrap<CountSummary[]>(await fetch(`${API_BASE_URL}/api/vision/risk-summary${periodQuery(period)}`));
}

export async function fetchStatusSummary(period: Period): Promise<CountSummary[]> {
  return unwrap<CountSummary[]>(await fetch(`${API_BASE_URL}/api/vision/status-summary${periodQuery(period)}`));
}

export async function fetchMetricsSummary(period: Period): Promise<MetricsSummary> {
  return unwrap<MetricsSummary>(await fetch(`${API_BASE_URL}/api/vision/metrics-summary${periodQuery(period)}`));
}

export function snapshotUrl(imagePath: string | null | undefined): string | null {
  if (!imagePath) return null;
  if (imagePath.startsWith('http://') || imagePath.startsWith('https://')) return imagePath;
  return `${API_BASE_URL}/${imagePath.replace(/^\/+/, '')}`;
}

function periodQuery(period: Period): string {
  const params = new URLSearchParams();
  if (period.from) params.set('from', period.from);
  if (period.to) params.set('to', period.to);
  const query = params.toString();
  return query ? `?${query}` : '';
}

async function unwrap<T>(response: Response): Promise<T> {
  if (!response.ok) {
    let message = `request failed with ${response.status}`;
    try {
      const body = (await response.json()) as { error?: string };
      if (body.error) message = body.error;
    } catch {
      // keep default message
    }
    throw new Error(message);
  }
  const body = (await response.json()) as ApiResponse<T>;
  return body.data;
}
