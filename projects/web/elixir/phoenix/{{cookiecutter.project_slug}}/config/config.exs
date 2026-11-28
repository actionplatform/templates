import Config

config :{{ cookiecutter.package_name }}, {{ cookiecutter.__module }}Web.Endpoint,
  adapter: Bandit.PhoenixAdapter,
  render_errors: [formats: [json: {{ cookiecutter.__module }}Web.ErrorJSON], layout: false]

config :phoenix, :json_library, Jason

config :logger, :default_formatter,
  format: "$time $metadata[$level] $message\n",
  metadata: [:request_id]

import_config "#{config_env()}.exs"
