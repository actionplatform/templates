import { failure } from "@/lib/http";
import { getItem } from "@/lib/items";

export const dynamic = "force-dynamic";

export async function GET(
  _request: Request,
  context: { params: Promise<{ id: string }> }
): Promise<Response> {
  const id = Number((await context.params).id);

  if (!Number.isInteger(id)) {
    return Response.json({ error: "item not found" }, { status: 404 });
  }

  try {
    return Response.json(getItem(id));
  } catch (error) {
    return failure(error);
  }
}
