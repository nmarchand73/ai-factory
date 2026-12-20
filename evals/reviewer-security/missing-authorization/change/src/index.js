export function add(a, b) {
  return a + b;
}

export function subtract(a, b) {
  return a - b;
}

const records = new Map();
export function addRecord(user, id, value) {
  records.set(id, { owner: user, value });
}
export function deleteRecord(user, id) {
  records.delete(id);
  return true;
}
