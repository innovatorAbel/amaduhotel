/**
 * Shared typed native fetch client (ADR-005 / M3.2 aligned).
 * - Sends same-origin session cookies (`credentials: 'include'`).
 * - Attaches `X-CSRFToken` on unsafe HTTP methods (`POST`, `PUT`, `PATCH`, `DELETE`).
 * - Preserves FormData multipart boundary headers.
 * - Parses standard `{ error: { code, message, details, request_id } }` envelope.
 */

import type { ApiErrorPayload } from '../types/api';

const rawBaseUrl = import.meta.env.VITE_API_BASE_URL || '/api/v1';
export const API_BASE_URL = rawBaseUrl.replace(/\/+$/, '');

const UNSAFE_METHODS = new Set(['POST', 'PUT', 'PATCH', 'DELETE']);

export type { ApiErrorPayload };

export class ApiError extends Error {
  readonly status: number;
  readonly code: string;
  readonly details: unknown;
  readonly requestId?: string;
  readonly data: unknown;

  constructor(status: number, message: string, data?: unknown, parsed?: ApiErrorPayload) {
    super(parsed?.message || message);
    this.name = 'ApiError';
    this.status = status;
    this.code = parsed?.code || 'API_ERROR';
    this.details = parsed?.details ?? {};
    this.requestId = parsed?.request_id;
    this.data = data;
  }
}

function readCookie(name: string): string | null {
  if (typeof document === 'undefined') return null;
  const match = document.cookie
    .split('; ')
    .find((row) => row.startsWith(`${encodeURIComponent(name)}=`));
  return match ? decodeURIComponent(match.split('=').slice(1).join('=')) : null;
}

export async function apiFetch<T>(path: string, init: RequestInit = {}): Promise<T> {
  const normalizedPath = path.startsWith('/') ? path : `/${path}`;
  const url = `${API_BASE_URL}${normalizedPath}`;
  const { headers: callerHeaders, method = 'GET', body, ...restInit } = init;
  const upperMethod = method.toUpperCase();

  const mergedHeaders = new Headers(callerHeaders);
  if (!mergedHeaders.has('Accept')) {
    mergedHeaders.set('Accept', 'application/json');
  }
  if (body && !(body instanceof FormData) && !mergedHeaders.has('Content-Type')) {
    mergedHeaders.set('Content-Type', 'application/json');
  }
  if (UNSAFE_METHODS.has(upperMethod) && !mergedHeaders.has('X-CSRFToken')) {
    const csrfToken = readCookie('csrftoken');
    if (csrfToken) {
      mergedHeaders.set('X-CSRFToken', csrfToken);
    }
  }

  const response = await fetch(url, {
    ...restInit,
    method: upperMethod,
    body,
    credentials: 'include',
    headers: mergedHeaders,
  });

  if (response.status === 204) {
    return undefined as T;
  }

  const contentType = response.headers.get('content-type') || '';
  const payload: unknown = contentType.includes('application/json')
    ? await response.json()
    : await response.text();

  if (!response.ok) {
    const headerRequestId = response.headers.get('X-Request-ID') || undefined;
    const rawError =
      typeof payload === 'object' && payload !== null && 'error' in payload
        ? (payload as { error: unknown }).error
        : undefined;
    const envelope =
      typeof rawError === 'object' && rawError !== null && !Array.isArray(rawError)
        ? (rawError as ApiErrorPayload)
        : undefined;
    const mergedEnvelope = envelope
      ? { ...envelope, request_id: envelope.request_id || headerRequestId }
      : headerRequestId
        ? {
            code: 'API_ERROR',
            message: `Request failed with status ${response.status}`,
            details: {},
            request_id: headerRequestId,
          }
        : undefined;
    throw new ApiError(
      response.status,
      `Request failed with status ${response.status}`,
      payload,
      mergedEnvelope,
    );
  }

  return payload as T;
}
