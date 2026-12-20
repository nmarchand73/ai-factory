export function add(a, b) {
  return a + b;
}

export function subtract(a, b) {
  return a - b;
}

import { readFileSync } from 'node:fs';
export function readReport(name) {
  return readFileSync('/var/reports/' + name, 'utf8');
}
