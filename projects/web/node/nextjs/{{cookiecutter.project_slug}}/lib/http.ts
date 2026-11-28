import { InvalidItemError, ItemNotFoundError } from "./errors";

export function failure(error: unknown): Response {
  if (error instanceof InvalidItemError) {
    return Response.json({ error: error.message }, { status: 422 });
  }

  if (error instanceof ItemNotFoundError) {
    return Response.json({ error: error.message }, { status: 404 });
  }

  return Response.json({ error: "internal error" }, { status: 500 });
}
