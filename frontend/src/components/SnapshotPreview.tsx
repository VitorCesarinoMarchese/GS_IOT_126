import { snapshotUrl } from '../lib/api';
import type { Detection } from '../lib/types';
import { Card, CardContent, CardHeader, CardTitle } from './ui/card';

export function SnapshotPreview({ detection }: { detection: Detection | null }) {
  const imageUrl = snapshotUrl(detection?.imagePath);

  return (
    <Card>
      <CardHeader>
        <CardTitle>Latest High Risk Snapshot</CardTitle>
      </CardHeader>
      <CardContent>
        {!imageUrl ? (
          <p className="text-sm text-slate-400">No critical visibility snapshot has been reported yet.</p>
        ) : (
          <figure className="space-y-3">
            <img src={imageUrl} alt="High risk lunar surface visibility snapshot" className="max-h-80 w-full rounded-lg border border-slate-700 object-cover" />
            <figcaption className="break-all text-xs text-slate-400">{detection?.imagePath}</figcaption>
          </figure>
        )}
      </CardContent>
    </Card>
  );
}
