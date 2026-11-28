defmodule {{ cookiecutter.__module }}.Application do
  @moduledoc false

  use Application

  @impl true
  def start(_type, _args) do
    children = [
      {{ cookiecutter.__module }}.Items,
      {{ cookiecutter.__module }}Web.Endpoint
    ]

    Supervisor.start_link(children, strategy: :one_for_one, name: {{ cookiecutter.__module }}.Supervisor)
  end
end
