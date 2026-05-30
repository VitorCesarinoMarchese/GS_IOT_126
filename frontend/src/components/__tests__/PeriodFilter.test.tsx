import { render, screen } from '@testing-library/react';
import userEvent from '@testing-library/user-event';

import { PeriodFilter } from '../PeriodFilter';

describe('PeriodFilter', () => {
  it('submits selected period dates', async () => {
    const user = userEvent.setup();
    const onApply = vi.fn();
    render(<PeriodFilter from="2026-05-01" to="2026-05-30" onApply={onApply} />);

    await user.clear(screen.getByLabelText('From'));
    await user.type(screen.getByLabelText('From'), '2026-05-10');
    await user.click(screen.getByRole('button', { name: /apply period/i }));

    expect(onApply).toHaveBeenCalledWith({ from: '2026-05-10', to: '2026-05-30' });
  });
});
