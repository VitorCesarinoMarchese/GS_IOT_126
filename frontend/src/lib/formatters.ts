import type { RiskLevel, VisibilityStatus } from './types';

export function formatVisibility(status: VisibilityStatus | string): string {
  return status.replaceAll('_', ' ').replace('or', 'or');
}

export function formatRisk(level: RiskLevel | string): string {
  return level;
}

export function formatPercent(value: number | null | undefined): string {
  if (value === null || value === undefined) {
    return '—';
  }
  return `${Math.round(value * 100)}%`;
}

export function formatMetric(value: number | null | undefined, digits = 1): string {
  if (value === null || value === undefined || Number.isNaN(value)) {
    return '—';
  }
  return value.toFixed(digits);
}

export function formatDateTime(value: string): string {
  if (!value) {
    return '—';
  }
  return new Intl.DateTimeFormat(undefined, {
    dateStyle: 'short',
    timeStyle: 'medium',
  }).format(new Date(value));
}

export function todayISODate(): string {
  return new Date().toISOString().slice(0, 10);
}

export function daysAgoISODate(days: number): string {
  const date = new Date();
  date.setDate(date.getDate() - days);
  return date.toISOString().slice(0, 10);
}

export function riskTone(level: RiskLevel): string {
  if (level === 'high') return 'critical';
  if (level === 'medium') return 'attention';
  return 'safe';
}
