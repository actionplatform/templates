defmodule {{ cookiecutter.__module }}Web.ItemControllerTest do
  use {{ cookiecutter.__module }}Web.ConnCase

  test "creates then fetches an item", %{conn: conn} do
    created = conn |> post("/api/v1/items", %{name: "pen"}) |> json_response(201)
    assert created["name"] == "pen"

    fetched = conn |> get("/api/v1/items/#{created["id"]}") |> json_response(200)
    assert fetched["name"] == "pen"
  end

  test "lists created items", %{conn: conn} do
    conn |> post("/api/v1/items", %{name: "list-me"}) |> json_response(201)

    names = conn |> get("/api/v1/items") |> json_response(200) |> Enum.map(& &1["name"])
    assert "list-me" in names
  end

  test "rejects a blank name", %{conn: conn} do
    assert conn |> post("/api/v1/items", %{name: "  "}) |> json_response(422)
  end

  test "rejects a long name", %{conn: conn} do
    assert conn |> post("/api/v1/items", %{name: String.duplicate("x", 41)}) |> json_response(422)
  end

  test "rejects a body without a name", %{conn: conn} do
    assert conn |> post("/api/v1/items", %{other: 1}) |> json_response(422)
  end

  test "unknown and non numeric ids are not found", %{conn: conn} do
    assert conn |> get("/api/v1/items/999999") |> json_response(404)
    assert conn |> get("/api/v1/items/abc") |> json_response(404)
  end
end
