import { render, screen } from '@testing-library/react';

import { LatestDetectionCards } from '../LatestDetectionCards';
import type { Detection } from '../../lib/types';

const detection: Detection = {
  id: 1,
  deviceId: 'lunar-dust-camera-01',
  visibilityStatus: 'dusty_or_smoky',
  riskLevel: 'medium',
  confidence: 0.91,
  brightness: 42.5,
  contrast: 18.7,
  blurScore: 120.3,
  dustScore: 71.2,
  edgeDensity: 0.14,
  frameSource: 'webcam',
  modelProvider: 'roboflow',
  imagePath: null,
  createdAt: '2026-05-30T15:30:00Z',
};

describe('LatestDetectionCards', () => {
  it('renders latest mission telemetry', () => {
    render(<LatestDetectionCards detection={detection} />);

    expect(screen.getByText('Latest Detection')).toBeInTheDocument();
    expect(screen.getByText('dusty or smoky')).toBeInTheDocument();
    expect(screen.getByText('91%')).toBeInTheDocument();
    expect(screen.getByText('71.2')).toBeInTheDocument();
  });

  it('renders an empty state when no latest detection exists', () => {
    render(<LatestDetectionCards detection={null} />);

    expect(screen.getByText('Awaiting first environmental vision scan.')).toBeInTheDocument();
  });
});
