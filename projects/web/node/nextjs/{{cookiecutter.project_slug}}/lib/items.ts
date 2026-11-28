import { InvalidItemError, ItemNotFoundError } from "./errors";

export const MAX_NAME = 40;

export interface Item {
  id: number;
  name: string;
}

const rows = new Map<number, Item>();
let lastId = 0;

export function listItems(): Item[] {
  return [...rows.values()];
}

export function getItem(id: number): Item {
  const item = rows.get(id);

  if (!item) {
    throw new ItemNotFoundError(`item ${id} not found`);
  }

  return item;
}

export function createItem(name: unknown): Item {
  if (typeof name !== "string" || name.trim() === "") {
    throw new InvalidItemError("name is required");
  }

  const trimmed = name.trim();

  if (trimmed.length > MAX_NAME) {
    throw new InvalidItemError(`name is longer than ${MAX_NAME} characters`);
  }

  lastId += 1;
  const item = { id: lastId, name: trimmed };
  rows.set(item.id, item);

  return item;
}

export function resetItems(): void {
  rows.clear();
  lastId = 0;
}
