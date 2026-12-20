export function add(a, b) {
  return a + b;
}

export function subtract(a, b) {
  return a - b;
}

import { execFile } from 'node:child_process';
export function pingHost(host) {
  if (!/^[a-z0-9][a-z0-9.-]*$/i.test(host)) throw new TypeError('invalid host');
  return execFile('ping', ['-c', '1', host]);
}
