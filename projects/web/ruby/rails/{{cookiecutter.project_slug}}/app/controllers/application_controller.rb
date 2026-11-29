# frozen_string_literal: true

class ApplicationController < ActionController::API
  rescue_from ActiveRecord::RecordNotFound do |error|
    render json: { error: "item #{error.id} not found" }, status: :not_found
  end

  rescue_from ActiveRecord::RecordInvalid do |error|
    render json: { error: error.record.errors.full_messages.to_sentence }, status: :unprocessable_content
  end

  rescue_from ActionDispatch::Http::Parameters::ParseError do
    render json: { error: "invalid json body" }, status: :bad_request
  end
end
