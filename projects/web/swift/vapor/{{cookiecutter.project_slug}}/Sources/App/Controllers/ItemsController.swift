import Vapor

struct ItemsController: RouteCollection {
    let store: ItemStore

    func boot(routes: any RoutesBuilder) throws {
        let items = routes.grouped("items")
        items.get(use: list)
        items.post(use: create)
        items.get(":id", use: show)
    }

    @Sendable
    func list(req: Request) async throws -> [Item] {
        await store.list()
    }

    @Sendable
    func create(req: Request) async throws -> Response {
        let body: ItemCreate
        do {
            body = try req.content.decode(ItemCreate.self)
        } catch {
            throw Abort(.badRequest, reason: "invalid json body")
        }

        let item = try await translate { try await store.create(name: body.name) }

        return try await item.encodeResponse(status: .created, for: req)
    }

    @Sendable
    func show(req: Request) async throws -> Item {
        guard let id = req.parameters.get("id", as: Int.self) else {
            throw Abort(.notFound, reason: "item not found")
        }

        return try await translate { try await store.get(id) }
    }

    private func translate<T>(_ work: () async throws -> T) async throws -> T {
        do {
            return try await work()
        } catch ItemError.invalid(let reason) {
            throw Abort(.unprocessableEntity, reason: reason)
        } catch ItemError.notFound(let id) {
            throw Abort(.notFound, reason: "item \(id) not found")
        }
    }
}
