import type { ReactNode } from 'react';
import { Flame, Gauge, MoonStar, Orbit, RadioTower, ShieldAlert, Siren } from 'lucide-react';

import { BrightnessChart } from '../components/BrightnessChart';
import { ConfidenceChart } from '../components/ConfidenceChart';
import { ContrastChart } from '../components/ContrastChart';
import { DesignSwitcher } from '../components/DesignSwitcher';
import { DetectionTable } from '../components/DetectionTable';
import { FireScoreChart } from '../components/FireScoreChart';
import { LatestDetectionCards } from '../components/LatestDetectionCards';
import { MetricsSummaryCards } from '../components/MetricsSummaryCards';
import { PeriodFilter } from '../components/PeriodFilter';
import { RiskBadge } from '../components/RiskBadge';
import { RiskSummaryChart } from '../components/RiskSummaryChart';
import { SmokeScoreChart } from '../components/SmokeScoreChart';
import { SnapshotPreview } from '../components/SnapshotPreview';
import { StatusSummaryChart } from '../components/StatusSummaryChart';
import { Alert } from '../components/ui/alert';
import { Card, CardContent, CardHeader, CardTitle } from '../components/ui/card';
import { formatHazardStatus, formatMetric, formatPercent } from '../lib/formatters';
import type { DashboardData } from './useDashboardData';
import { useDashboardData } from './useDashboardData';

export function MissionControlDashboard() {
  const data = useDashboardData();

  return (
    <DashboardShell
      data={data}
      icon={<Flame className="h-9 w-9 text-red-400" />}
      eyebrow="LunarFire Watch"
      title="Mission Control Fire Safety Dashboard"
      subtitle="Monitor de segurança do habitat para classificação visual de fogo, fumaça e condições críticas em ambientes isolados ou extremos."
    >
      <LatestDetectionCards detection={data.latest} />
      <MetricsSummaryCards summary={data.metricsSummary} />

      <section className="grid gap-4 xl:grid-cols-2">
        <FireScoreChart detections={data.detections} />
        <SmokeScoreChart detections={data.detections} />
        <BrightnessChart detections={data.detections} />
        <ContrastChart detections={data.detections} />
        <ConfidenceChart detections={data.detections} />
      </section>

      <section className="grid gap-4 xl:grid-cols-2">
        <RiskSummaryChart data={data.riskSummary} />
        <StatusSummaryChart data={data.statusSummary} />
      </section>

      <section className="grid gap-4 xl:grid-cols-[1fr_22rem]">
        <DetectionTable detections={data.detections} />
        <SnapshotPreview detection={data.snapshotDetection} />
      </section>
    </DashboardShell>
  );
}

export function HabitatOpsDashboard() {
  const data = useDashboardData();

  return (
    <DashboardShell
      data={data}
      icon={<RadioTower className="h-9 w-9 text-red-400" />}
      eyebrow="Habitat Fire & Smoke Monitor"
      title="Habitat Ops Console"
      subtitle="Layout operacional com cartões críticos à esquerda e telemetria histórica à direita para decisão rápida da equipe do habitat."
      mainClassName="max-w-[90rem]"
    >
      <section className="grid gap-4 xl:grid-cols-[26rem_1fr]">
        <aside className="space-y-4">
          <LatestDetectionCards detection={data.latest} />
          <SnapshotPreview detection={data.snapshotDetection} />
          <RiskSummaryChart data={data.riskSummary} />
        </aside>
        <div className="space-y-4">
          <MetricsSummaryCards summary={data.metricsSummary} />
          <section className="grid gap-4 lg:grid-cols-2">
            <FireScoreChart detections={data.detections} />
            <SmokeScoreChart detections={data.detections} />
            <ConfidenceChart detections={data.detections} />
            <StatusSummaryChart data={data.statusSummary} />
          </section>
          <DetectionTable detections={data.detections} />
        </div>
      </section>
    </DashboardShell>
  );
}

export function OrbitalRadarDashboard() {
  const data = useDashboardData();

  return (
    <DashboardShell
      data={data}
      icon={<Orbit className="h-9 w-9 animate-orbit-pulse text-red-400" />}
      eyebrow="Orbital Hazard Telemetry"
      title="Orbital Radar Board"
      subtitle="Layout centralizado no status de perigo, inspirado em radar orbital para leitura visual rápida durante a demonstração."
    >
      {data.loading ? (
        <OrbitalRadarSkeleton />
      ) : (
        <>
          <section className="grid animate-dashboard-enter gap-4 xl:grid-cols-[1fr_22rem]">
            <HazardRadarCard data={data} />
            <div className="space-y-4">
              <RiskSummaryChart data={data.riskSummary} />
              <StatusSummaryChart data={data.statusSummary} />
            </div>
          </section>

          <section className="grid animate-dashboard-enter gap-4 xl:grid-cols-3">
            <FireScoreChart detections={data.detections} />
            <SmokeScoreChart detections={data.detections} />
            <ConfidenceChart detections={data.detections} />
          </section>

          <section className="grid animate-dashboard-enter gap-4 xl:grid-cols-[1fr_22rem]">
            <DetectionTable detections={data.detections} />
            <SnapshotPreview detection={data.snapshotDetection} />
          </section>
        </>
      )}
    </DashboardShell>
  );
}

export function EmergencyWallDashboard() {
  const data = useDashboardData();

  return (
    <DashboardShell
      data={data}
      icon={<Siren className="h-9 w-9 text-red-200" />}
      eyebrow="Emergency Habitat Monitor"
      title="Emergency Response Wall"
      subtitle="Layout de alto contraste com foco em alerta, snapshot e tabela para resposta emergencial contra fogo e fumaça."
      headerClassName="border-red-500/60 bg-red-950/40 shadow-red-950/50"
      mainClassName="max-w-[92rem]"
    >
      <section className="grid gap-4 xl:grid-cols-[1.2fr_0.8fr]">
        <EmergencyStatusCard data={data} />
        <SnapshotPreview detection={data.snapshotDetection} />
      </section>

      <section className="grid gap-4 xl:grid-cols-2">
        <DetectionTable detections={data.detections} />
        <div className="space-y-4">
          <MetricsSummaryCards summary={data.metricsSummary} />
          <RiskSummaryChart data={data.riskSummary} />
          <StatusSummaryChart data={data.statusSummary} />
        </div>
      </section>

      <section className="grid gap-4 xl:grid-cols-2">
        <FireScoreChart detections={data.detections} />
        <SmokeScoreChart detections={data.detections} />
      </section>
    </DashboardShell>
  );
}

export const Dashboard = OrbitalRadarDashboard;

interface ShellProps {
  data: DashboardData;
  icon: ReactNode;
  eyebrow: string;
  title: string;
  subtitle: string;
  children: ReactNode;
  headerClassName?: string;
  mainClassName?: string;
}

function DashboardShell({ data, icon, eyebrow, title, subtitle, children, headerClassName, mainClassName = 'max-w-7xl' }: ShellProps) {
  return (
    <main className={`mx-auto flex ${mainClassName} flex-col gap-6 px-4 py-6 sm:px-6 lg:px-8`}>
      <DesignSwitcher />
      <header className={`flex flex-col gap-4 rounded-2xl border border-red-500/30 bg-slate-950/70 p-6 shadow-2xl shadow-red-950/30 lg:flex-row lg:items-center lg:justify-between ${headerClassName ?? ''}`}>
        <div>
          <div className="flex items-center gap-3 text-red-200">
            <MoonStar className="h-8 w-8" />
            <span className="text-sm font-semibold uppercase tracking-[0.35em]">{eyebrow}</span>
          </div>
          <h1 className="mt-3 flex items-center gap-3 text-3xl font-bold text-white sm:text-4xl">
            {icon} {title}
          </h1>
          <p className="mt-2 max-w-3xl text-slate-300">{subtitle}</p>
        </div>
        <PeriodFilter from={data.period.from} to={data.period.to} onApply={data.setPeriod} />
      </header>

      <DashboardAlerts data={data} />
      {children}
    </main>
  );
}

function DashboardAlerts({ data }: { data: DashboardData }) {
  return (
    <>
      {data.error && <Alert className="border-red-400/50 bg-red-500/10 text-red-100">Erro na API Mission Control: {data.error}</Alert>}
      {data.loading && <Alert>Sincronizando telemetria de fogo e fumaça...</Alert>}
      {data.latest?.riskLevel === 'high' && <Alert className="border-red-400/50 bg-red-500/10 text-red-100">Critical Fire Alert: condição de alto risco detectada pelo LunarFire Watch.</Alert>}
    </>
  );
}

function OrbitalRadarSkeleton() {
  return (
    <section role="status" aria-label="Carregando radar orbital" className="grid animate-dashboard-enter gap-4 xl:grid-cols-[1fr_22rem]">
      <Card className="overflow-hidden border-red-500/40 bg-[radial-gradient(circle_at_center,rgba(239,68,68,0.18),rgba(15,23,42,0.9)_45%,rgba(2,6,23,0.96)_70%)]">
        <CardHeader>
          <CardTitle>Central Hazard Radar</CardTitle>
        </CardHeader>
        <CardContent>
          <div className="relative mx-auto flex aspect-square max-h-[26rem] max-w-[26rem] items-center justify-center overflow-hidden rounded-full border border-red-400/40 bg-slate-950/80 shadow-inner shadow-red-950/70">
            <div data-testid="radar-sweep" className="absolute inset-0 animate-radar-sweep bg-[conic-gradient(from_0deg,rgba(239,68,68,0.44),transparent_35%,transparent_100%)]" />
            <div className="absolute h-3/4 w-3/4 rounded-full border border-red-400/20" />
            <div className="absolute h-1/2 w-1/2 rounded-full border border-red-400/20" />
            <div className="absolute h-1/4 w-1/4 rounded-full border border-red-400/20" />
            <div className="relative z-10 w-2/3 space-y-4">
              <SkeletonBlock className="mx-auto h-4 w-32" />
              <SkeletonBlock className="mx-auto h-10 w-48" />
              <SkeletonBlock className="mx-auto h-6 w-24" />
            </div>
          </div>
        </CardContent>
      </Card>

      <div className="space-y-4">
        <SkeletonPanel title="Risk Summary by Level" />
        <SkeletonPanel title="Hazard Class Summary" />
      </div>

      <section className="grid gap-4 xl:col-span-2 xl:grid-cols-3">
        <SkeletonPanel title="Fire Score History" tall />
        <SkeletonPanel title="Smoke Score History" tall />
        <SkeletonPanel title="Roboflow Confidence History" tall />
      </section>
    </section>
  );
}

function SkeletonPanel({ title, tall = false }: { title: string; tall?: boolean }) {
  return (
    <Card className="animate-pulse border-red-500/20">
      <CardHeader>
        <CardTitle>{title}</CardTitle>
      </CardHeader>
      <CardContent>
        <div className={tall ? 'space-y-4 py-8' : 'space-y-3'}>
          <SkeletonBlock className="h-4 w-3/4" />
          <SkeletonBlock className="h-4 w-1/2" />
          <SkeletonBlock className={tall ? 'h-28 w-full' : 'h-16 w-full'} />
        </div>
      </CardContent>
    </Card>
  );
}

function SkeletonBlock({ className = '' }: { className?: string }) {
  return <div data-testid="skeleton-block" className={`rounded-lg bg-red-300/15 shadow-inner shadow-red-950/40 ${className}`} />;
}

function HazardRadarCard({ data }: { data: DashboardData }) {
  const latest = data.latest;

  return (
    <Card className="overflow-hidden border-red-500/40 bg-[radial-gradient(circle_at_center,rgba(239,68,68,0.22),rgba(15,23,42,0.88)_45%,rgba(2,6,23,0.96)_70%)]">
      <CardHeader>
        <CardTitle className="flex items-center gap-2"><Gauge className="h-5 w-5" /> Central Hazard Radar</CardTitle>
      </CardHeader>
      <CardContent>
        <div className="mx-auto flex aspect-square max-h-[26rem] max-w-[26rem] flex-col items-center justify-center rounded-full border border-red-400/50 bg-slate-950/70 text-center shadow-inner shadow-red-950/70">
          <p className="text-xs uppercase tracking-[0.35em] text-red-200">Hazard Status</p>
          <div className="mt-3 text-4xl font-black text-white">{formatHazardStatus(latest?.hazardStatus)}</div>
          <div className="mt-4">{latest ? <RiskBadge level={latest.riskLevel} /> : <span className="text-slate-400">Sem dados</span>}</div>
          <p className="mt-4 text-sm text-slate-300">Fire {formatMetric(latest?.fireScore)} / Smoke {formatMetric(latest?.smokeScore)}</p>
          <p className="text-sm text-slate-400">Confidence {formatPercent(latest?.confidence)}</p>
        </div>
      </CardContent>
    </Card>
  );
}

function EmergencyStatusCard({ data }: { data: DashboardData }) {
  const latest = data.latest;

  return (
    <Card className="border-red-500/60 bg-red-950/30">
      <CardHeader>
        <CardTitle className="flex items-center gap-2 text-red-100"><ShieldAlert className="h-5 w-5" /> Emergency Status</CardTitle>
      </CardHeader>
      <CardContent>
        <div className="grid gap-4 md:grid-cols-3">
          <div className="rounded-xl border border-red-400/40 bg-slate-950/80 p-5 md:col-span-2">
            <p className="text-xs uppercase tracking-[0.3em] text-red-200">Latest Hazard Detection</p>
            <div className="mt-3 text-5xl font-black text-white">{formatHazardStatus(latest?.hazardStatus)}</div>
            <p className="mt-3 text-slate-300">Roboflow confidence {formatPercent(latest?.confidence)}</p>
          </div>
          <div className="rounded-xl border border-red-400/40 bg-red-500/20 p-5">
            <p className="text-xs uppercase tracking-[0.3em] text-red-100">Risk</p>
            <div className="mt-4">{latest ? <RiskBadge level={latest.riskLevel} /> : <span className="text-slate-300">Sem dados</span>}</div>
            <p className="mt-5 text-sm text-red-100">Fire {formatMetric(latest?.fireScore)}</p>
            <p className="text-sm text-red-100">Smoke {formatMetric(latest?.smokeScore)}</p>
          </div>
        </div>
      </CardContent>
    </Card>
  );
}
