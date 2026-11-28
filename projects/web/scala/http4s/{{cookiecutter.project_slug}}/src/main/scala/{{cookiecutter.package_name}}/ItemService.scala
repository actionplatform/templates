package {{ cookiecutter.package_name }}

import cats.effect.{IO, Ref}

enum ItemError(val message: String):
  case Invalid(reason: String) extends ItemError(reason)
  case NotFound(id: Int) extends ItemError(s"item $id not found")

final class ItemService private (state: Ref[IO, (Int, Map[Int, Item])]):
  import ItemService.MaxName

  def list: IO[List[Item]] = state.get.map(_._2.values.toList.sortBy(_.id))

  def get(id: Int): IO[Either[ItemError, Item]] =
    state.get.map(_._2.get(id).toRight(ItemError.NotFound(id)))

  def create(name: String): IO[Either[ItemError, Item]] =
    val trimmed = name.trim
    if trimmed.isEmpty then IO.pure(Left(ItemError.Invalid("name is required")))
    else if trimmed.length > MaxName then
      IO.pure(Left(ItemError.Invalid(s"name is longer than $MaxName characters")))
    else
      state.modify { case (last, rows) =>
        val item = Item(last + 1, trimmed)
        ((last + 1, rows + (item.id -> item)), Right(item))
      }

object ItemService:
  val MaxName = 40

  def make: IO[ItemService] =
    Ref.of[IO, (Int, Map[Int, Item])]((0, Map.empty)).map(new ItemService(_))
