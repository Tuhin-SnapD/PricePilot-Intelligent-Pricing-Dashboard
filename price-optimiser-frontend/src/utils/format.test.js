import { formatCurrency, formatNumber, formatPercent } from './format';

describe('formatCurrency', () => {
  test('formats numbers and numeric strings as USD', () => {
    expect(formatCurrency(1234.5)).toBe('$1,234.50');
    expect(formatCurrency('1234.5')).toBe('$1,234.50');
  });

  test('falls back for empty and non-numeric values', () => {
    expect(formatCurrency(null)).toBe('—');
    expect(formatCurrency(undefined)).toBe('—');
    expect(formatCurrency('not a number')).toBe('—');
    expect(formatCurrency(null, 'n/a')).toBe('n/a');
  });
});

describe('formatNumber', () => {
  test('formats with grouping', () => {
    expect(formatNumber(1234.5)).toBe('1,234.5');
  });

  test('falls back for non-numeric values', () => {
    expect(formatNumber(undefined)).toBe('—');
  });
});

describe('formatPercent', () => {
  test('formats with the requested precision', () => {
    expect(formatPercent(12.345)).toBe('12.3%');
    expect(formatPercent(12.345, 2)).toBe('12.35%');
  });

  test('falls back for non-numeric values', () => {
    expect(formatPercent('abc')).toBe('—');
  });
});
