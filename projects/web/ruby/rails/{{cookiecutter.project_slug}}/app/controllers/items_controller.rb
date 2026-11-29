# frozen_string_literal: true

class ItemsController < ApplicationController
  def index
    render json: Item.order(:id).as_json(only: %i[id name])
  end

  def show
    render json: Item.find(params.expect(:id)).as_json(only: %i[id name])
  end

  def create
    item = Item.create!(name: params[:name])
    render json: item.as_json(only: %i[id name]), status: :created
  end
end
