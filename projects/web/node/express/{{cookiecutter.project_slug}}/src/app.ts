import express, {
  type ErrorRequestHandler,
  type Express,
  type RequestHandler,
} from "express";

import { healthRouter } from "./api/health.js";
import { itemsRouter } from "./api/v1/items.js";
import {
  BadRequestError,
  InvalidItemError,
  ItemNotFoundError,
} from "./errors.js";
import { ItemsService } from "./services/items.js";

export const API_V1_PREFIX = "/api/v1";

const notFound: RequestHandler = (_req, res) => {
  res.status(404).json({ error: "not found" });
};

const errorHandler: ErrorRequestHandler = (error, _req, res, _next) => {
  if (error instanceof InvalidItemError) {
    res.status(422).json({ error: error.message });
  } else if (error instanceof ItemNotFoundError) {
    res.status(404).json({ error: error.message });
  } else if (
    error instanceof BadRequestError ||
    error?.type === "entity.parse.failed"
  ) {
    res.status(400).json({ error: "invalid json body" });
  } else {
    res.status(500).json({ error: "internal error" });
  }
};

export function createApp(items = new ItemsService()): Express {
  const app = express();

  app.disable("x-powered-by");
  app.use(express.json());
  app.use(healthRouter);
  app.use(`${API_V1_PREFIX}/items`, itemsRouter(items));
  app.use(notFound);
  app.use(errorHandler);

  return app;
}
