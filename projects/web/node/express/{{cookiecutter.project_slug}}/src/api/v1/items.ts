import { Router } from "express";

import { BadRequestError, ItemNotFoundError } from "../../errors.js";
import type { ItemsService } from "../../services/items.js";

export function itemsRouter(items: ItemsService): Router {
  const router = Router();

  router.get("/", (_req, res) => {
    res.json(items.list());
  });

  router.post("/", (req, res) => {
    const body: unknown = req.body;

    if (typeof body !== "object" || body === null || Array.isArray(body)) {
      throw new BadRequestError();
    }

    res.status(201).json(items.create((body as { name?: unknown }).name));
  });

  router.get("/:id", (req, res) => {
    const id = Number(req.params.id);

    if (!Number.isInteger(id)) {
      throw new ItemNotFoundError("item not found");
    }

    res.json(items.get(id));
  });

  return router;
}
