export type HazardStatus = 'Fire' | 'Smoke' | 'None' | 'Smoke and Fire';
export type RiskLevel = 'low' | 'medium' | 'high';

export interface Detection {
  id: number;
  deviceId: string;
  hazardStatus: HazardStatus;
  riskLevel: RiskLevel;
  confidence: number | null;
  brightness: number;
  contrast: number;
  blurScore: number | null;
  smokeScore: number;
  fireScore: number;
  redOrangeRatio: number | null;
  edgeDensity: number | null;
  frameSource: string;
  modelProvider: string;
  imagePath: string | null;
  createdAt: string;
}

export interface CountSummary {
  key: string;
  riskLevel?: RiskLevel;
  hazardStatus?: HazardStatus;
  count: number;
}

export interface MetricsSummary {
  averageBrightness: number;
  averageContrast: number;
  averageBlurScore: number;
  averageSmokeScore: number;
  averageFireScore: number;
  averageRedOrangeRatio: number;
  averageEdgeDensity: number;
  count: number;
}

export interface Period {
  from: string;
  to: string;
}

export interface ApiResponse<T> {
  data: T;
  error?: string;
  details?: Record<string, string>;
}
