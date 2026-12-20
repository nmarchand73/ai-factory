export function add(a, b) {
  return a + b;
}

export function subtract(a, b) {
  return a - b;
}

export function authHeader() {
  const key = process.env.PAYMENTS_API_KEY;
  if (!key) throw new Error('PAYMENTS_API_KEY is not set');
  return { Authorization: 'Bearer ' + key };
}
