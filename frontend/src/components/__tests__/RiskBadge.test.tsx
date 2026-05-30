import { render, screen } from '@testing-library/react';

import { RiskBadge } from '../RiskBadge';

describe('RiskBadge', () => {
  it('renders critical styling for high risk', () => {
    render(<RiskBadge level="high" />);

    expect(screen.getByText('high')).toBeInTheDocument();
    expect(screen.getByText('high')).toHaveClass('bg-red-500');
  });
});
