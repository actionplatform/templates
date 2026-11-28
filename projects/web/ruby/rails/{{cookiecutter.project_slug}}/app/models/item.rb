# frozen_string_literal: true

class Item < ApplicationRecord
  MAX_NAME = 40

  normalizes :name, with: ->(name) { name.strip }

  validates :name, presence: true, length: { maximum: MAX_NAME }
end
