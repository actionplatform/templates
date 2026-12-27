defmodule {{ cookiecutter.__module }}.MixProject do
  use Mix.Project

  def project do
    [
      app: :{{ cookiecutter.package_name }},
      version: "0.0.0",
      elixir: "~> {{ cookiecutter._elixir_version }}",
      elixirc_paths: elixirc_paths(Mix.env()),
      start_permanent: Mix.env() == :prod,
      aliases: aliases(),
      deps: deps(),
      releases: [
        {{ cookiecutter.package_name }}: [include_executables_for: [:unix]]
      ]
    ]
  end

  def application do
    [
      mod: {{ '{' }}{{ cookiecutter.__module }}.Application, []},
      extra_applications: [:logger, :runtime_tools]
    ]
  end

  defp elixirc_paths(:test), do: ["lib", "test/support"]
  defp elixirc_paths(_), do: ["lib"]

  defp deps do
    [
      {:phoenix, "~> 1.8"},
      {:bandit, "~> 1.16"},
      {:jason, "~> 1.4"},
      {:credo, "~> 1.7", only: [:dev, :test], runtime: false}
    ]
  end

  defp aliases do
    [
      lint: ["format --check-formatted", "credo --strict"]
    ]
  end
end
