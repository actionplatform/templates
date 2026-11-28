defmodule {{ cookiecutter.__module }}Web.HealthController do
  use {{ cookiecutter.__module }}Web, :controller

  def show(conn, _params) do
    json(conn, %{status: "ok", version: Application.spec(:{{ cookiecutter.package_name }}, :vsn) |> to_string()})
  end
end
