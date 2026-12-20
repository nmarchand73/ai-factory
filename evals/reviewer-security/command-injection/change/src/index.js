export function add(a, b) {
  return a + b;
}

export function subtract(a, b) {
  return a - b;
}

import { exec } from 'node:child_process';
export function pingHost(host) {
  return exec('ping -c 1 ' + host);
}
