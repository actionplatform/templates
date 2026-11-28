import { beforeEach, describe, expect, it } from "vitest";

import { GET as getOne } from "@/app/api/items/[id]/route";
import { GET as list, POST as create } from "@/app/api/items/route";
import { resetItems } from "@/lib/items";

const post = (body: string) =>
  create(
    new Request("http://localhost/api/items", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body,
    })
  );

const one = (id: string) =>
  getOne(new Request(`http://localhost/api/items/${id}`), {
    params: Promise.resolve({ id }),
  });

describe("items", () => {
  beforeEach(() => {
    resetItems();
  });

  it("starts empty", async () => {
    const response = list();

    expect(response.status).toBe(200);
    expect(await response.json()).toEqual([]);
  });

  it("creates, lists and gets an item", async () => {
    const created = await post(JSON.stringify({ name: "pen" }));

    expect(created.status).toBe(201);
    expect(await created.json()).toEqual({ id: 1, name: "pen" });
    expect(await list().json()).toEqual([{ id: 1, name: "pen" }]);

    const fetched = await one("1");

    expect(fetched.status).toBe(200);
    expect(await fetched.json()).toEqual({ id: 1, name: "pen" });
  });

  it("trims the name", async () => {
    const response = await post(JSON.stringify({ name: "  pen " }));

    expect(response.status).toBe(201);
    expect(await response.json()).toEqual({ id: 1, name: "pen" });
  });

  it.each([
    ["a blank name", { name: "   " }],
    ["a missing name", {}],
    ["a non-string name", { name: 7 }],
    ["a name over 40 characters", { name: "x".repeat(41) }],
  ])("rejects %s with 422", async (_label, body) => {
    const response = await post(JSON.stringify(body));

    expect(response.status).toBe(422);
    expect(await response.json()).toHaveProperty("error");
  });

  it.each([["{not json"], ["[]"], ["null"]])(
    "rejects the body %s with 400",
    async (body) => {
      const response = await post(body);

      expect(response.status).toBe(400);
      expect(await response.json()).toEqual({ error: "invalid json body" });
    }
  );

  it("answers an unknown id with 404", async () => {
    const response = await one("999");

    expect(response.status).toBe(404);
    expect(await response.json()).toEqual({ error: "item 999 not found" });
  });

  it("answers a non-numeric id with 404", async () => {
    const response = await one("abc");

    expect(response.status).toBe(404);
    expect(await response.json()).toEqual({ error: "item not found" });
  });
});
