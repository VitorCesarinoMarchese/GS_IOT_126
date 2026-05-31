import { formatDateTime, formatHazardStatus, formatMetric, formatPercent } from '../lib/formatters';
import type { Detection } from '../lib/types';
import { RiskBadge } from './RiskBadge';
import { Card, CardContent, CardHeader, CardTitle } from './ui/card';
import { Table, TBody, Td, Th, THead, Tr } from './ui/table';

export function DetectionTable({ detections }: { detections: Detection[] }) {
  return (
    <Card>
      <CardHeader>
        <CardTitle>Fire Safety Detection History</CardTitle>
      </CardHeader>
      <CardContent>
        {detections.length === 0 ? (
          <p className="text-sm text-slate-400">Nenhuma detecção no período selecionado da missão.</p>
        ) : (
          <div className="overflow-x-auto">
            <Table>
              <THead>
                <Tr>
                  <Th>Captured</Th>
                  <Th>Device</Th>
                  <Th>Hazard Status</Th>
                  <Th>Risk</Th>
                  <Th>Confidence</Th>
                  <Th>Fire</Th>
                  <Th>Smoke</Th>
                  <Th>Red/Orange</Th>
                </Tr>
              </THead>
              <TBody>
                {detections.map((detection) => (
                  <Tr key={detection.id}>
                    <Td>{formatDateTime(detection.createdAt)}</Td>
                    <Td>{detection.deviceId}</Td>
                    <Td>{formatHazardStatus(detection.hazardStatus)}</Td>
                    <Td><RiskBadge level={detection.riskLevel} /></Td>
                    <Td>{formatPercent(detection.confidence)}</Td>
                    <Td>{formatMetric(detection.fireScore)}</Td>
                    <Td>{formatMetric(detection.smokeScore)}</Td>
                    <Td>{formatMetric(detection.redOrangeRatio, 3)}</Td>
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
