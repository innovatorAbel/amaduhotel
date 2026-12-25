/** Shared API contract types matching backend M3.3 standards. */

export interface ApiErrorPayload {
  code: string;
  message: string;
  details: Record<string, unknown> | unknown[];
  request_id?: string;
}

export interface ApiErrorEnvelope {
  error: ApiErrorPayload;
}

export interface PaginatedResponse<T> {
  count: number;
  next: string | null;
  previous: string | null;
  results: T[];
}

export interface HealthResponse {
  status: 'ok' | 'degraded';
  service: string;
  api_version: string;
  database: 'ok' | 'unavailable';
}

export interface LivenessResponse {
  status: 'ok';
  service: string;
  api_version: string;
}
