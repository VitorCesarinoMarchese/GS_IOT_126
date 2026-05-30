import type { HTMLAttributes, PropsWithChildren } from 'react';

function cn(...classes: Array<string | undefined | false>) {
  return classes.filter(Boolean).join(' ');
}

export function Alert({ className, ...props }: PropsWithChildren<HTMLAttributes<HTMLDivElement>>) {
  return <div role="alert" className={cn('rounded-xl border border-amber-400/40 bg-amber-500/10 p-4 text-sm text-amber-100', className)} {...props} />;
}
