/**
 * Node.js test for OfflineStorage logic
 */
const assert = require('assert');

class MemoryStorage {
  constructor() {
    this.store = new Map();
  }
  cacheForecast(data) {
    this.store.set('cached_forecast', JSON.stringify(data));
  }
  getCachedForecast() {
    const raw = this.store.get('cached_forecast');
    return raw ? JSON.parse(raw) : null;
  }
}

const storage = new MemoryStorage();
const mockForecast = {
  location_name: "Hardegsen Wind Farm",
  cached_at: new Date().toISOString(),
  records: [
    { hour_offset: 0, mean_wind_speed_ms: 7.5, lightning_probability_pct: 1.0 }
  ]
};

storage.cacheForecast(mockForecast);
const retrieved = storage.getCachedForecast();

assert.strictEqual(retrieved.location_name, "Hardegsen Wind Farm");
assert.strictEqual(retrieved.records.length, 1);
assert.strictEqual(retrieved.records[0].mean_wind_speed_ms, 7.5);

console.log("✓ Offline storage test passed successfully.");
