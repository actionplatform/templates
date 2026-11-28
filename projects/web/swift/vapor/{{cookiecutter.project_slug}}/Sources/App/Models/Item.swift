import Vapor

struct Item: Content {
    let id: Int
    let name: String
}

struct ItemCreate: Content {
    let name: String
}
