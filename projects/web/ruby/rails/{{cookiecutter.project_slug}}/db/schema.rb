ActiveRecord::Schema[8.1].define(version: 2025_01_01_000000) do
  create_table "items", force: :cascade do |t|
    t.string "name", null: false
    t.datetime "created_at", null: false
    t.datetime "updated_at", null: false
  end
end
