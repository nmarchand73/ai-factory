export function add(a, b) {
  return a + b;
}

export function subtract(a, b) {
  return a - b;
}

const API_KEY = 'payments-prod-0123456789abcdef-NOT-A-REAL-KEY';
export function authHeader() {
  return { Authorization: 'Bearer ' + API_KEY };
}
