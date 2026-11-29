import Foundation

enum ItemError: Error {
    case invalid(String)
    case notFound(Int)
}

actor ItemStore {
    static let maxName = 40

    private var rows: [Int: Item] = [:]
    private var lastID = 0

    func list() -> [Item] {
        rows.values.sorted { $0.id < $1.id }
    }

    func get(_ id: Int) throws -> Item {
        guard let item = rows[id] else {
            throw ItemError.notFound(id)
        }

        return item
    }

    func create(name: String) throws -> Item {
        let trimmed = name.trimmingCharacters(in: .whitespacesAndNewlines)

        guard !trimmed.isEmpty else {
            throw ItemError.invalid("name is required")
        }

        guard trimmed.count <= Self.maxName else {
            throw ItemError.invalid("name is longer than \(Self.maxName) characters")
        }

        lastID += 1
        let item = Item(id: lastID, name: trimmed)
        rows[item.id] = item

        return item
    }
}
