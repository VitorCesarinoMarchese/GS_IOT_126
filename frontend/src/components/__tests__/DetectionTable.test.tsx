import { render, screen } from '@testing-library/react';

import { DetectionTable } from '../DetectionTable';
import type { Detection } from '../../lib/types';

const row: Detection = {
  id: 7,
  deviceId: 'lunar-dust-camera-01',
  visibilityStatus: 'critical_visibility',
  riskLevel: 'high',
  confidence: 0.98,
  brightness: 12,
  contrast: 6,
  blurScore: 40,
  dustScore: 91,
  edgeDensity: 0.01,
  frameSource: 'webcam',
  modelProvider: 'roboflow',
  imagePath: 'snapshots/high-risk.jpg',
  createdAt: '2026-05-30T15:30:00Z',
};

describe('DetectionTable', () => {
  it('renders detection rows', () => {
    render(<DetectionTable detections={[row]} />);

    expect(screen.getByText('lunar-dust-camera-01')).toBeInTheDocument();
    expect(screen.getByText('critical visibility')).toBeInTheDocument();
    expect(screen.getByText('91.0')).toBeInTheDocument();
  });

  it('renders an empty state', () => {
    render(<DetectionTable detections={[]} />);

    expect(screen.getByText('No detections in the selected mission window.')).toBeInTheDocument();
  });
});
