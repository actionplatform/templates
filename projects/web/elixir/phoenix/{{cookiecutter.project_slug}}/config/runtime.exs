import Config

if config_env() == :prod do
  port = String.to_integer(System.get_env("PORT") || "8000")

  secret_key_base =
    System.get_env("SECRET_KEY_BASE") ||
      raise "environment variable SECRET_KEY_BASE is missing; generate one with: mix phx.gen.secret"

  config :{{ cookiecutter.package_name }}, {{ cookiecutter.__module }}Web.Endpoint,
    http: [ip: {0, 0, 0, 0}, port: port],
    secret_key_base: secret_key_base,
    server: true
end
