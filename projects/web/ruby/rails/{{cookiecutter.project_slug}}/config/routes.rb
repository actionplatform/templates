# frozen_string_literal: true

Rails.application.routes.draw do
  get "health", to: "health#show"

  scope "api/v1" do
    resources :items, only: %i[index show create]
  end
end
