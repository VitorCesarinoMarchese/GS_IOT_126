import {
  EmergencyWallDashboard,
  HabitatOpsDashboard,
  MissionControlDashboard,
  OrbitalRadarDashboard,
} from './pages/Dashboard';

const routes = {
  '/': MissionControlDashboard,
  '/designs/mission-control': MissionControlDashboard,
  '/designs/habitat-ops': HabitatOpsDashboard,
  '/designs/orbital-radar': OrbitalRadarDashboard,
  '/designs/emergency-wall': EmergencyWallDashboard,
} as const;

export default function App() {
  const path = normalizePath(window.location.pathname);
  const Dashboard = routes[path as keyof typeof routes] ?? MissionControlDashboard;
  return <Dashboard />;
}

function normalizePath(path: string) {
  return path.length > 1 ? path.replace(/\/+$/, '') : path;
}
