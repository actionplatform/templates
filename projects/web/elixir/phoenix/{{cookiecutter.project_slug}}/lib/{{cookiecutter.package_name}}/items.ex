defmodule {{ cookiecutter.__module }}.Items do
  @moduledoc """
  In-memory items, standing in for a database or an external API. Replace the storage; keep the functions.
  """

  use Agent

  @max_name 40

  def start_link(_opts) do
    Agent.start_link(fn -> %{last_id: 0, rows: %{}} end, name: __MODULE__)
  end

  def list do
    Agent.get(__MODULE__, fn state -> state.rows |> Map.values() |> Enum.sort_by(& &1.id) end)
  end

  def get(id) do
    case Agent.get(__MODULE__, fn state -> Map.fetch(state.rows, id) end) do
      {:ok, item} -> {:ok, item}
      :error -> {:error, :not_found}
    end
  end

  def create(name) when is_binary(name) do
    name = String.trim(name)

    cond do
      name == "" ->
        {:error, {:invalid, "name is required"}}

      String.length(name) > @max_name ->
        {:error, {:invalid, "name is longer than #{@max_name} characters"}}

      true ->
        {:ok, insert(name)}
    end
  end

  def create(_name), do: {:error, {:invalid, "name is required"}}

  defp insert(name) do
    Agent.get_and_update(__MODULE__, fn state ->
      id = state.last_id + 1
      item = %{id: id, name: name}
      {item, %{state | last_id: id, rows: Map.put(state.rows, id, item)}}
    end)
  end
end
