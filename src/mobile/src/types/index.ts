export type Role = 'site_technician' | 'site_manager';

export type TaskId =
  | 'blade_delamination_repair'
  | 'blade_replacement'
  | 'tower_nacelle_inspection'
  | 'crane_operation'
  | 'major_corrective_maintenance'
  | 'site_access_authorization';

export type ActionRecommendation = 'GO' | 'NO_GO' | 'DELAY';

export interface WorkingWindow {
  start_time: string;
  end_time: string;
  duration_hours: number;
}

export interface AssessmentResult {
  role: Role;
  task: TaskId;
  action: ActionRecommendation;
  recommended_window: WorkingWindow | null;
  explanation: string;
  critical_hazards: string[];
  is_cached_fallback: boolean;
}

export interface WeatherRecord {
  timestamp: string;
  hour_offset: number;
  mean_wind_speed_ms: number;
  wind_gusts_ms: number;
  lightning_probability_pct: number;
  precipitation_mm_h: number;
  temperature_c: number;
  relative_humidity_pct: number;
}

export interface CachedForecastData {
  location_name: string;
  cached_at: string;
  records: WeatherRecord[];
}
