export function add(a, b) {
  return a + b;
}

export function subtract(a, b) {
  return a - b;
}

export function resetToken() {
  return Math.random().toString(36).slice(2);
}
