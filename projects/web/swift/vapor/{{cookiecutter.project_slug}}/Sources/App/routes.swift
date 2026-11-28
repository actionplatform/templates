import Vapor

func routes(_ app: Application) throws {
    app.get("health") { _ in
        Health(status: "ok", version: version)
    }

    try app.grouped("api", "v1").register(collection: ItemsController(store: ItemStore()))
}
