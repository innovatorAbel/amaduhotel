import { apiFetch } from './apiClient';

export interface HealthResponse {
  status: 'ok' | 'degraded';
  service: string;
  api_version: string;
  database: 'ok' | 'unavailable';
}

export function fetchHealth(): Promise<HealthResponse> {
  return apiFetch<HealthResponse>('/health/');
}
