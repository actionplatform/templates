defmodule {{ cookiecutter.__module }}Web.HealthControllerTest do
  use {{ cookiecutter.__module }}Web.ConnCase, async: true

  test "GET /health reports status and version", %{conn: conn} do
    body = conn |> get("/health") |> json_response(200)

    assert body["status"] == "ok"
    assert body["version"] == "0.0.0"
  end
end
