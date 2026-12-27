use axum::Json;

use crate::VERSION;
use crate::models::Health;

/// Every API exposes the version at `/health`.
pub async fn health() -> Json<Health> {
    Json(Health {
        status: "ok",
        version: VERSION,
    })
}
