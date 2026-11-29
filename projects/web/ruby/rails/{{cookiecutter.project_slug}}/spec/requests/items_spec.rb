# frozen_string_literal: true

RSpec.describe "items" do
  def post_item(body)
    post "/api/v1/items", params: body, headers: { "CONTENT_TYPE" => "application/json" }
  end

  it "starts empty" do
    get "/api/v1/items"

    expect(response).to have_http_status(:ok)
    expect(response.parsed_body).to eq([])
  end

  it "creates, lists and gets an item" do
    post_item({ name: "pen" }.to_json)

    expect(response).to have_http_status(:created)
    created = response.parsed_body
    expect(created).to include("name" => "pen")

    get "/api/v1/items"
    expect(response.parsed_body).to eq([created])

    get "/api/v1/items/#{created['id']}"
    expect(response).to have_http_status(:ok)
    expect(response.parsed_body).to eq(created)
  end

  it "trims the name" do
    post_item({ name: "  pen " }.to_json)

    expect(response).to have_http_status(:created)
    expect(response.parsed_body).to include("name" => "pen")
  end

  [
    ["a blank name", { name: "   " }],
    ["a missing name", {}],
    ["a name over 40 characters", { name: "x" * 41 }]
  ].each do |label, body|
    it "rejects #{label} with 422" do
      post_item(body.to_json)

      expect(response).to have_http_status(:unprocessable_content)
      expect(response.parsed_body).to have_key("error")
    end
  end

  it "rejects a malformed body with 400" do
    post_item("{not json")

    expect(response).to have_http_status(:bad_request)
    expect(response.parsed_body).to eq("error" => "invalid json body")
  end

  it "answers an unknown id with 404" do
    get "/api/v1/items/999"

    expect(response).to have_http_status(:not_found)
    expect(response.parsed_body).to eq("error" => "item 999 not found")
  end
end
