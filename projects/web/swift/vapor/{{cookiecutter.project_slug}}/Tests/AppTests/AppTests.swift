import XCTVapor

@testable import App

final class AppTests: XCTestCase {
    private func withApp(_ body: (Application) async throws -> Void) async throws {
        let app = try await Application.make(.testing)
        do {
            try await configure(app)
            try await body(app)
        } catch {
            try await app.asyncShutdown()
            throw error
        }
        try await app.asyncShutdown()
    }

    func testHealth() async throws {
        try await withApp { app in
            try await app.test(.GET, "health") { res async in
                XCTAssertEqual(res.status, .ok)
                XCTAssertEqual(try? res.content.decode(Health.self).status, "ok")
                XCTAssertEqual(try? res.content.decode(Health.self).version, version)
            }
        }
    }

    func testCreateThenGetItem() async throws {
        try await withApp { app in
            try await app.test(
                .POST, "api/v1/items",
                beforeRequest: { req in try req.content.encode(ItemCreate(name: "pen")) }
            ) { res async in
                XCTAssertEqual(res.status, .created)
                XCTAssertEqual(try? res.content.decode(Item.self).name, "pen")
            }
            try await app.test(.GET, "api/v1/items/1") { res async in
                XCTAssertEqual(res.status, .ok)
                XCTAssertEqual(try? res.content.decode(Item.self).name, "pen")
            }
            try await app.test(.GET, "api/v1/items") { res async in
                XCTAssertEqual(res.status, .ok)
                XCTAssertEqual(try? res.content.decode([Item].self).count, 1)
            }
        }
    }

    func testBlankNameIsUnprocessable() async throws {
        try await withApp { app in
            try await app.test(
                .POST, "api/v1/items",
                beforeRequest: { req in try req.content.encode(ItemCreate(name: "  ")) }
            ) { res async in
                XCTAssertEqual(res.status, .unprocessableEntity)
            }
        }
    }

    func testLongNameIsUnprocessable() async throws {
        try await withApp { app in
            let name = String(repeating: "x", count: 41)
            try await app.test(
                .POST, "api/v1/items",
                beforeRequest: { req in try req.content.encode(ItemCreate(name: name)) }
            ) { res async in
                XCTAssertEqual(res.status, .unprocessableEntity)
            }
        }
    }

    func testMalformedBodyIsBadRequest() async throws {
        try await withApp { app in
            try await app.test(
                .POST, "api/v1/items",
                beforeRequest: { req in
                    req.headers.contentType = .json
                    req.body = ByteBuffer(string: "not json")
                }
            ) { res async in
                XCTAssertEqual(res.status, .badRequest)
            }
        }
    }

    func testUnknownItemIsNotFound() async throws {
        try await withApp { app in
            try await app.test(.GET, "api/v1/items/999") { res async in
                XCTAssertEqual(res.status, .notFound)
            }
            try await app.test(.GET, "api/v1/items/abc") { res async in
                XCTAssertEqual(res.status, .notFound)
            }
        }
    }
}
