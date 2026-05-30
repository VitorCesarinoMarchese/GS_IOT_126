import { FormEvent, useEffect, useState } from 'react';

import type { Period } from '../lib/types';
import { Button } from './ui/button';
import { Input } from './ui/input';

interface Props extends Period {
  onApply: (period: Period) => void;
}

export function PeriodFilter({ from, to, onApply }: Props) {
  const [localFrom, setLocalFrom] = useState(from);
  const [localTo, setLocalTo] = useState(to);

  useEffect(() => {
    setLocalFrom(from);
    setLocalTo(to);
  }, [from, to]);

  function handleSubmit(event: FormEvent) {
    event.preventDefault();
    onApply({ from: localFrom, to: localTo });
  }

  return (
    <form onSubmit={handleSubmit} className="flex flex-col gap-3 rounded-xl border border-slate-700/70 bg-slate-900/70 p-4 md:flex-row md:items-end">
      <div className="grid gap-1">
        <label htmlFor="from" className="text-xs font-semibold uppercase tracking-widest text-slate-400">From</label>
        <Input id="from" type="date" value={localFrom} onChange={(event) => setLocalFrom(event.target.value)} />
      </div>
      <div className="grid gap-1">
        <label htmlFor="to" className="text-xs font-semibold uppercase tracking-widest text-slate-400">To</label>
        <Input id="to" type="date" value={localTo} onChange={(event) => setLocalTo(event.target.value)} />
      </div>
      <Button type="submit">Apply Period</Button>
    </form>
  );
}
