import { Router } from "express";

import { VERSION } from "../version.js";

export const healthRouter = Router().get("/health", (_req, res) => {
  res.json({ status: "ok", version: VERSION });
});
