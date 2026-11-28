import { failure } from "@/lib/http";
import { createItem, listItems } from "@/lib/items";

export const dynamic = "force-dynamic";

export function GET(): Response {
  return Response.json(listItems());
}

export async function POST(request: Request): Promise<Response> {
  const body: unknown = await request.json().catch(() => undefined);

  if (typeof body !== "object" || body === null || Array.isArray(body)) {
    return Response.json({ error: "invalid json body" }, { status: 400 });
  }

  try {
    return Response.json(createItem((body as { name?: unknown }).name), {
      status: 201,
    });
  } catch (error) {
    return failure(error);
  }
}
