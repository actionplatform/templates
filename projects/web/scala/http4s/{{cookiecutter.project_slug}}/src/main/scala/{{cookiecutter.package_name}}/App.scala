package {{ cookiecutter.package_name }}

import cats.effect.IO
import org.http4s.{HttpApp, HttpRoutes, Response}
import org.http4s.circe.CirceEntityCodec.*
import org.http4s.dsl.io.*
import org.http4s.server.Router

object App:
  val Version = "0.0.0"
  val ApiV1Prefix = "/api/v1"

  def routes(items: ItemService): HttpApp[IO] =
    val health = HttpRoutes.of[IO] { case GET -> Root / "health" =>
      Ok(Health("ok", Version))
    }

    val api = HttpRoutes.of[IO] {
      case GET -> Root / "items"        => items.list.flatMap(Ok(_))
      case req @ POST -> Root / "items" =>
        req.attemptAs[ItemCreate].value.flatMap {
          case Left(_)     => BadRequest(ErrorBody("invalid json body"))
          case Right(body) => items.create(body.name).flatMap(created)
        }
      case GET -> Root / "items" / IntVar(id) => items.get(id).flatMap(found)
      case GET -> Root / "items" / _          => NotFound(ErrorBody("item not found"))
    }

    Router("/" -> health, ApiV1Prefix -> api).orNotFound

  private def created(result: Either[ItemError, Item]): IO[Response[IO]] =
    result.fold(failure, item => Created(item))

  private def found(result: Either[ItemError, Item]): IO[Response[IO]] =
    result.fold(failure, item => Ok(item))

  private def failure(error: ItemError): IO[Response[IO]] = error match
    case ItemError.Invalid(_)  => UnprocessableContent(ErrorBody(error.message))
    case ItemError.NotFound(_) => NotFound(ErrorBody(error.message))
