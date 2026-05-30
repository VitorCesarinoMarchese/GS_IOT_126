import type { HTMLAttributes, PropsWithChildren, TdHTMLAttributes, ThHTMLAttributes } from 'react';

function cn(...classes: Array<string | undefined | false>) {
  return classes.filter(Boolean).join(' ');
}

export function Table({ className, ...props }: PropsWithChildren<HTMLAttributes<HTMLTableElement>>) {
  return <table className={cn('w-full border-collapse text-left text-sm', className)} {...props} />;
}

export function THead(props: PropsWithChildren<HTMLAttributes<HTMLTableSectionElement>>) {
  return <thead className="border-b border-slate-700 text-xs uppercase tracking-widest text-slate-400" {...props} />;
}

export function TBody(props: PropsWithChildren<HTMLAttributes<HTMLTableSectionElement>>) {
  return <tbody className="divide-y divide-slate-800" {...props} />;
}

export function Tr(props: PropsWithChildren<HTMLAttributes<HTMLTableRowElement>>) {
  return <tr className="hover:bg-slate-800/40" {...props} />;
}

export function Th({ className, ...props }: PropsWithChildren<ThHTMLAttributes<HTMLTableCellElement>>) {
  return <th className={cn('px-4 py-3 font-medium', className)} {...props} />;
}

export function Td({ className, ...props }: PropsWithChildren<TdHTMLAttributes<HTMLTableCellElement>>) {
  return <td className={cn('px-4 py-3 text-slate-200', className)} {...props} />;
}
