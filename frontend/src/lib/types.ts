export type VisibilityStatus = 'clear' | 'low_light' | 'dusty_or_smoky' | 'critical_visibility';
export type RiskLevel = 'low' | 'medium' | 'high';

export interface Detection {
  id: number;
  deviceId: string;
  visibilityStatus: VisibilityStatus;
  riskLevel: RiskLevel;
  confidence: number | null;
  brightness: number;
  contrast: number;
  blurScore: number | null;
  dustScore: number;
  edgeDensity: number | null;
  frameSource: string;
  modelProvider: string;
  imagePath: string | null;
  createdAt: string;
}

export interface CountSummary {
  key: string;
  riskLevel?: RiskLevel;
  visibilityStatus?: VisibilityStatus;
  count: number;
}

export interface MetricsSummary {
  averageBrightness: number;
  averageContrast: number;
  averageBlurScore: number;
  averageDustScore: number;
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
