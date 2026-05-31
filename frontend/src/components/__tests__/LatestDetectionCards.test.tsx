import { render, screen } from '@testing-library/react';

import { LatestDetectionCards } from '../LatestDetectionCards';
import type { Detection } from '../../lib/types';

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

describe('LatestDetectionCards', () => {
  it('renders latest fire safety telemetry', () => {
    render(<LatestDetectionCards detection={detection} />);

    expect(screen.getByText('Latest Hazard Detection')).toBeInTheDocument();
    expect(screen.getByText('Smoke and Fire')).toBeInTheDocument();
    expect(screen.getByText('94%')).toBeInTheDocument();
    expect(screen.getByText('91.2')).toBeInTheDocument();
  });

  it('renders an empty state when no latest detection exists', () => {
    render(<LatestDetectionCards detection={null} />);

    expect(screen.getByText('Aguardando o primeiro scan de fogo e fumaça.')).toBeInTheDocument();
  });
});
