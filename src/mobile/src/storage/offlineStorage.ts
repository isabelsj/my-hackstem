/**
 * Offline Storage Service
 * Provides local caching and persistence for forecast data and task assessments.
 */
import { AssessmentResult, CachedForecastData } from '../types';

class OfflineStorageService {
  private inMemoryStore: Map<string, string> = new Map();

  // Save weather forecast for offline usage
  async cacheForecast(data: CachedForecastData): Promise<void> {
    this.inMemoryStore.set('cached_forecast', JSON.stringify(data));
  }

  // Retrieve cached weather forecast
  async getCachedForecast(): Promise<CachedForecastData | null> {
    const raw = this.inMemoryStore.get('cached_forecast');
    if (!raw) return null;
    try {
      return JSON.parse(raw) as CachedForecastData;
    } catch {
      return null;
    }
  }

  // Save last assessment
  async cacheAssessment(taskKey: string, assessment: AssessmentResult): Promise<void> {
    this.inMemoryStore.set(`assessment_${taskKey}`, JSON.stringify(assessment));
  }

  // Retrieve last assessment
  async getCachedAssessment(taskKey: string): Promise<AssessmentResult | null> {
    const raw = this.inMemoryStore.get(`assessment_${taskKey}`);
    if (!raw) return null;
    try {
      return JSON.parse(raw) as AssessmentResult;
    } catch {
      return null;
    }
  }

  // Check if cached data exists
  async hasOfflineData(): Promise<boolean> {
    return this.inMemoryStore.has('cached_forecast');
  }

  // Clear cache
  async clear(): Promise<void> {
    this.inMemoryStore.clear();
  }
}

export const offlineStorage = new OfflineStorageService();
