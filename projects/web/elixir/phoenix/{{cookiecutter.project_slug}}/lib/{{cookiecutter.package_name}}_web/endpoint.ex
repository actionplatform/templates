defmodule {{ cookiecutter.__module }}Web.Endpoint do
  use Phoenix.Endpoint, otp_app: :{{ cookiecutter.package_name }}

  plug Plug.RequestId
  plug Plug.Telemetry, event_prefix: [:phoenix, :endpoint]

  plug Plug.Parsers,
    parsers: [:json],
    pass: ["application/json"],
    json_decoder: Phoenix.json_library()

  plug Plug.MethodOverride
  plug Plug.Head
  plug {{ cookiecutter.__module }}Web.Router
end
