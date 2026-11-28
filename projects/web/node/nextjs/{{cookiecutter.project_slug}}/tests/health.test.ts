import { describe, expect, it } from "vitest";

import { GET } from "@/app/api/health/route";
import { VERSION } from "@/lib/version";

describe("GET /api/health", () => {
  it("reports the version", async () => {
    const response = GET();

    expect(response.status).toBe(200);
    expect(await response.json()).toEqual({ status: "ok", version: VERSION });
  });
});
