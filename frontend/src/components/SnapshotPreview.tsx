import { snapshotUrl } from '../lib/api';
import type { Detection } from '../lib/types';
import { Card, CardContent, CardHeader, CardTitle } from './ui/card';

export function SnapshotPreview({ detection }: { detection: Detection | null }) {
  const imageUrl = snapshotUrl(detection?.imagePath);

  return (
    <Card>
      <CardHeader>
        <CardTitle>Latest High Risk Fire Snapshot</CardTitle>
      </CardHeader>
      <CardContent>
        {!imageUrl ? (
          <p className="text-sm text-slate-400">Nenhum snapshot crítico de fogo/fumaça foi registrado ainda.</p>
        ) : (
          <figure className="space-y-3">
            <img src={imageUrl} alt="High risk fire and smoke snapshot" className="max-h-80 w-full rounded-lg border border-slate-700 object-cover" />
            <figcaption className="break-all text-xs text-slate-400">{detection?.imagePath}</figcaption>
          </figure>
        )}
      </CardContent>
    </Card>
  );
}
