import request from "supertest";
import { describe, expect, it } from "vitest";

import { createApp } from "../src/app.js";
import { VERSION } from "../src/version.js";

describe("GET /health", () => {
  it("reports the version", async () => {
    const response = await request(createApp()).get("/health");

    expect(response.status).toBe(200);
    expect(response.body).toEqual({ status: "ok", version: VERSION });
  });

  it("answers an unknown route with the error shape", async () => {
    const response = await request(createApp()).get("/nope");

    expect(response.status).toBe(404);
    expect(response.body).toEqual({ error: "not found" });
  });
});
