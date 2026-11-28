defmodule {{ cookiecutter.__module }}Web.Router do
  use {{ cookiecutter.__module }}Web, :router

  pipeline :api do
    plug :accepts, ["json"]
  end

  get "/health", {{ cookiecutter.__module }}Web.HealthController, :show

  scope "/api/v1", {{ cookiecutter.__module }}Web do
    pipe_through :api

    get "/items", ItemController, :index
    post "/items", ItemController, :create
    get "/items/:id", ItemController, :show
  end
end
