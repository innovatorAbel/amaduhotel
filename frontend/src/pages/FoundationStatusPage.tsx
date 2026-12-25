import { useQuery } from '@tanstack/react-query';

import { fetchHealth } from '../services/healthService';

/** Minimal Phase 1 connectivity verification view. Not the hotel homepage. */
export function FoundationStatusPage() {
  const { data, isLoading, isError, refetch } = useQuery({
    queryKey: ['health'],
    queryFn: fetchHealth,
    retry: false,
  });

  return (
    <section className="rounded-lg border border-slate-200 bg-white p-6">
      <h1 className="text-lg font-semibold text-slate-900">Technical Foundation Status</h1>
      <p className="mt-1 text-sm text-slate-600">
        Phase 1 verification shell only. UI pages will be implemented in later phases using approved
        Stitch references.
      </p>

      <div className="mt-6 rounded-md border border-slate-200 bg-slate-50 p-4 text-sm">
        <div className="flex items-center justify-between">
          <span className="font-medium text-slate-700">API Health (`/api/v1/health/`)</span>
          <button
            type="button"
            onClick={() => void refetch()}
            className="rounded border border-slate-300 bg-white px-2.5 py-1 text-xs font-medium text-slate-700 hover:bg-slate-100"
          >
            Recheck
          </button>
        </div>

        {isLoading && <p className="mt-3 text-slate-500">Checking backend connectivity…</p>}
        {isError && (
          <p className="mt-3 text-red-700">
            Backend unreachable. Start Django on port 8000 to verify the Vite `/api` proxy.
          </p>
        )}
        {data && (
          <dl className="mt-3 grid grid-cols-2 gap-2 text-slate-700 sm:grid-cols-4">
            <div>
              <dt className="text-xs text-slate-500">Service</dt>
              <dd className="font-medium">{data.service}</dd>
            </div>
            <div>
              <dt className="text-xs text-slate-500">Status</dt>
              <dd className="font-medium">{data.status}</dd>
            </div>
            <div>
              <dt className="text-xs text-slate-500">API Version</dt>
              <dd className="font-medium">{data.api_version}</dd>
            </div>
            <div>
              <dt className="text-xs text-slate-500">Database</dt>
              <dd className="font-medium">{data.database}</dd>
            </div>
          </dl>
        )}
      </div>
    </section>
  );
}
