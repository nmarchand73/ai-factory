export function add(a, b) {
  return a + b;
}

export function subtract(a, b) {
  return a - b;
}

export function queryByName(name) {
  return { text: 'SELECT * FROM users WHERE name = $1', values: [name] };
}
