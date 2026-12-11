import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';

const readOnly = (req: { method?: string }) => req.method === 'GET' ? undefined : false as const;
const proxy = {
  '^/api/team-status$': { target: 'http://127.0.0.1:9130', bypass: readOnly },
  '^/api/jira-live$': { target: 'http://127.0.0.1:5174', rewrite: () => '/laporan.json', bypass: readOnly },
  '^/api/jira-live$': { target: 'http://127.0.0.1:5174', rewrite: () => '/laporan.json', bypass: readOnly },
  '^/api/kanban/new-team$': {
    target: 'http://127.0.0.1:9131',
    bypass(req: { method?: string }) {
      if (req.method !== 'GET') return false;
    },
  },
};

export default defineConfig({ plugins: [react()], server: { host: '127.0.0.1', proxy }, preview: { host: '127.0.0.1', proxy } });
