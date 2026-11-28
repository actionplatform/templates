import Vapor

struct Health: Content {
    let status: String
    let version: String
}
