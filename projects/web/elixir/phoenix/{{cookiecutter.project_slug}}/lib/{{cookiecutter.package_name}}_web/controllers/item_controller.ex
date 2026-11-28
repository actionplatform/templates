defmodule {{ cookiecutter.__module }}Web.ItemController do
  use {{ cookiecutter.__module }}Web, :controller

  action_fallback {{ cookiecutter.__module }}Web.FallbackController

  def index(conn, _params) do
    json(conn, {{ cookiecutter.__module }}.Items.list())
  end

  def create(conn, %{"name" => name}) do
    with {:ok, item} <- {{ cookiecutter.__module }}.Items.create(name) do
      conn
      |> put_status(:created)
      |> json(item)
    end
  end

  def create(_conn, _params), do: {:error, {:invalid, "name is required"}}

  def show(conn, %{"id" => id}) do
    with {int, ""} <- Integer.parse(id),
         {:ok, item} <- {{ cookiecutter.__module }}.Items.get(int) do
      json(conn, item)
    else
      _ -> {:error, :not_found}
    end
  end
end
