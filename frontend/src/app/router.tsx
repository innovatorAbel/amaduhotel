import { createBrowserRouter } from 'react-router-dom';

import { AppShell } from '../layouts/AppShell';
import { FoundationStatusPage } from '../pages/FoundationStatusPage';
import { NotFoundPage } from '../pages/NotFoundPage';

export const router = createBrowserRouter([
  {
    element: <AppShell />,
    children: [
      { path: '/', element: <FoundationStatusPage /> },
      { path: '*', element: <NotFoundPage /> },
    ],
  },
]);
