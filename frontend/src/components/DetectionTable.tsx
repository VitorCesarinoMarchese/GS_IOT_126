import { formatDateTime, formatMetric, formatPercent, formatVisibility } from '../lib/formatters';
import type { Detection } from '../lib/types';
import { RiskBadge } from './RiskBadge';
import { Card, CardContent, CardHeader, CardTitle } from './ui/card';
import { Table, TBody, Td, Th, THead, Tr } from './ui/table';

export function DetectionTable({ detections }: { detections: Detection[] }) {
  return (
    <Card>
      <CardHeader>
        <CardTitle>Environmental Vision Scan History</CardTitle>
      </CardHeader>
      <CardContent>
        {detections.length === 0 ? (
          <p className="text-sm text-slate-400">No detections in the selected mission window.</p>
        ) : (
          <div className="overflow-x-auto">
            <Table>
              <THead>
                <Tr>
                  <Th>Captured</Th>
                  <Th>Device</Th>
                  <Th>Visibility Status</Th>
                  <Th>Risk</Th>
                  <Th>Confidence</Th>
                  <Th>Dust</Th>
                  <Th>Brightness</Th>
                  <Th>Contrast</Th>
                </Tr>
              </THead>
              <TBody>
                {detections.map((detection) => (
                  <Tr key={detection.id}>
                    <Td>{formatDateTime(detection.createdAt)}</Td>
                    <Td>{detection.deviceId}</Td>
                    <Td>{formatVisibility(detection.visibilityStatus)}</Td>
                    <Td><RiskBadge level={detection.riskLevel} /></Td>
                    <Td>{formatPercent(detection.confidence)}</Td>
                    <Td>{formatMetric(detection.dustScore)}</Td>
                    <Td>{formatMetric(detection.brightness)}</Td>
                    <Td>{formatMetric(detection.contrast)}</Td>
                  </Tr>
                ))}
              </TBody>
            </Table>
          </div>
        )}
      </CardContent>
    </Card>
  );
}
