import { render, screen } from '@testing-library/react';

import App from './App';
import type { Detection, MetricsSummary } from './lib/types';

const detection: Detection = {
  id: 1,
  deviceId: 'lunar-fire-camera-01',
  hazardStatus: 'Smoke and Fire',
  riskLevel: 'high',
  confidence: 0.94,
  brightness: 82.5,
  contrast: 33.2,
  blurScore: 150.4,
  smokeScore: 68.5,
  fireScore: 91.2,
  redOrangeRatio: 0.28,
  edgeDensity: 0.11,
  frameSource: 'webcam',
  modelProvider: 'roboflow',
  imagePath: null,
  createdAt: '2026-05-30T15:30:00Z',
};

const metrics: MetricsSummary = {
  averageBrightness: 82.5,
  averageContrast: 33.2,
  averageBlurScore: 150.4,
  averageSmokeScore: 68.5,
  averageFireScore: 91.2,
  averageRedOrangeRatio: 0.28,
  averageEdgeDensity: 0.11,
  count: 1,
};

function mockDashboardApi() {
  vi.stubGlobal('fetch', vi.fn(async (input: RequestInfo | URL) => {
    const url = String(input);
    if (url.includes('/latest')) throw new Error('latest endpoint should not be called by the frontend');
    if (url.includes('/risk-summary')) return jsonResponse({ data: [{ key: 'high', riskLevel: 'high', count: 1 }] });
    if (url.includes('/status-summary')) return jsonResponse({ data: [{ key: 'Smoke and Fire', hazardStatus: 'Smoke and Fire', count: 1 }] });
    if (url.includes('/metrics-summary')) return jsonResponse({ data: metrics });
    return jsonResponse({ data: [detection] });
  }));
}

function jsonResponse(body: unknown) {
  return new Response(JSON.stringify(body), {
    status: 200,
    headers: { 'Content-Type': 'application/json' },
  });
}

function renderPath(path: string) {
  window.history.pushState({}, '', path);
  mockDashboardApi();
  render(<App />);
}

function renderPathWithPendingApi(path: string) {
  window.history.pushState({}, '', path);
  vi.stubGlobal('fetch', vi.fn(() => new Promise<Response>(() => undefined)));
  render(<App />);
}

describe('App dashboard design routes', () => {
  afterEach(() => {
    vi.unstubAllGlobals();
    window.history.pushState({}, '', '/');
  });

  it.each([
    ['/designs/mission-control', 'Mission Control Fire Safety Dashboard'],
    ['/designs/habitat-ops', 'Habitat Ops Console'],
    ['/designs/orbital-radar', 'Orbital Radar Board'],
    ['/designs/emergency-wall', 'Emergency Response Wall'],
  ])('renders %s', (path, heading) => {
    renderPath(path);

    expect(screen.getByRole('heading', { name: new RegExp(heading, 'i') })).toBeInTheDocument();
    expect(screen.getByRole('link', { name: /Mission Control/i })).toHaveAttribute('href', '/designs/mission-control');
    expect(screen.getByRole('link', { name: /Habitat Ops/i })).toHaveAttribute('href', '/designs/habitat-ops');
    expect(screen.getByRole('link', { name: /Orbital Radar/i })).toHaveAttribute('href', '/designs/orbital-radar');
    expect(screen.getByRole('link', { name: /Emergency Wall/i })).toHaveAttribute('href', '/designs/emergency-wall');
  });

  it('uses Orbital Radar as the default design', () => {
    renderPath('/');

    expect(screen.getByRole('heading', { name: /Orbital Radar Board/i })).toBeInTheDocument();
    expect(screen.getByRole('link', { name: /Orbital Radar/i })).toHaveClass('bg-red-500');
  });

  it('uses red as the primary route accent', () => {
    renderPath('/designs/mission-control');

    expect(screen.getByRole('link', { name: /Mission Control/i })).toHaveClass('bg-red-500');
  });

  it('does not call the latest endpoint directly', () => {
    renderPath('/designs/orbital-radar');

    expect(fetch).not.toHaveBeenCalledWith(expect.stringContaining('/api/vision/detections/latest'));
  });

  it('renders animated skeletons while Orbital Radar telemetry loads', () => {
    renderPathWithPendingApi('/designs/orbital-radar');

    expect(screen.getByRole('status', { name: /carregando radar orbital/i })).toBeInTheDocument();
    expect(screen.getAllByTestId('skeleton-block').length).toBeGreaterThan(3);
    expect(screen.getByTestId('radar-sweep')).toHaveClass('animate-radar-sweep');
  });
});
