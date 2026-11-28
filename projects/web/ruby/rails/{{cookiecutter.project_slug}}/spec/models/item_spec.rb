# frozen_string_literal: true

RSpec.describe Item do
  it "strips the name" do
    expect(described_class.new(name: "  pen ").name).to eq("pen")
  end

  it "requires a name" do
    expect(described_class.new(name: " ")).not_to be_valid
  end

  it "limits the name to #{described_class::MAX_NAME} characters" do
    expect(described_class.new(name: "x" * 41)).not_to be_valid
    expect(described_class.new(name: "x" * 40)).to be_valid
  end
end
