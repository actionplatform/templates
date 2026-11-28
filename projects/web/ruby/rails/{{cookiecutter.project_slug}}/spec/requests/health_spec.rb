# frozen_string_literal: true

RSpec.describe "GET /health" do
  it "reports the version" do
    get "/health"

    expect(response).to have_http_status(:ok)
    expect(response.parsed_body).to eq("status" => "ok", "version" => App::VERSION)
  end

  it "answers an unknown route with 404" do
    get "/nope"

    expect(response).to have_http_status(:not_found)
  end
end
