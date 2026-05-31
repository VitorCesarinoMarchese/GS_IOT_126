export const dashboardDesignRoutes = [
  { href: '/designs/mission-control', label: 'Mission Control' },
  { href: '/designs/habitat-ops', label: 'Habitat Ops' },
  { href: '/designs/orbital-radar', label: 'Orbital Radar' },
  { href: '/designs/emergency-wall', label: 'Emergency Wall' },
] as const;

interface Props {
  activePath?: string;
}

export function DesignSwitcher({ activePath = window.location.pathname }: Props) {
  const normalizedPath = activePath === '/' ? '/designs/mission-control' : trimTrailingSlash(activePath);

  return (
    <nav aria-label="Dashboard design options" className="flex flex-wrap gap-2 rounded-xl border border-red-500/20 bg-red-950/20 p-2">
      {dashboardDesignRoutes.map((route) => {
        const active = normalizedPath === route.href;
        return (
          <a
            key={route.href}
            href={route.href}
            className={[
              'rounded-lg px-3 py-2 text-xs font-semibold uppercase tracking-widest transition',
              active ? 'bg-red-500 text-white shadow-lg shadow-red-950/40' : 'bg-slate-950/70 text-red-100 hover:bg-red-500/20',
            ].join(' ')}
          >
            {route.label}
          </a>
        );
      })}
    </nav>
  );
}

function trimTrailingSlash(path: string) {
  return path.length > 1 ? path.replace(/\/+$/, '') : path;
}
