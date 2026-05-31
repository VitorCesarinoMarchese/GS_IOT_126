import { render, screen } from '@testing-library/react';

import { DetectionTable } from '../DetectionTable';
import type { Detection } from '../../lib/types';

const row: Detection = {
  id: 7,
  deviceId: 'lunar-fire-camera-01',
  hazardStatus: 'Fire',
  riskLevel: 'high',
  confidence: 0.98,
  brightness: 120,
  contrast: 36,
  blurScore: 40,
  smokeScore: 22,
  fireScore: 91,
  redOrangeRatio: 0.31,
  edgeDensity: 0.01,
  frameSource: 'webcam',
  modelProvider: 'roboflow',
  imagePath: 'snapshots/high-risk.jpg',
  createdAt: '2026-05-30T15:30:00Z',
};

describe('DetectionTable', () => {
  it('renders detection rows', () => {
    render(<DetectionTable detections={[row]} />);

    expect(screen.getByText('lunar-fire-camera-01')).toBeInTheDocument();
    expect(screen.getAllByText('Fire').length).toBeGreaterThan(0);
    expect(screen.getByText('91.0')).toBeInTheDocument();
  });

  it('renders an empty state', () => {
    render(<DetectionTable detections={[]} />);

    expect(screen.getByText('Nenhuma detecção no período selecionado da missão.')).toBeInTheDocument();
  });
});
