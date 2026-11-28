import Config

config :{{ cookiecutter.package_name }}, {{ cookiecutter.__module }}Web.Endpoint,
  http: [ip: {127, 0, 0, 1}, port: 4002],
  secret_key_base: String.duplicate("test-only-secret-", 8),
  server: false

config :logger, level: :warning
