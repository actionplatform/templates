package {{ cookiecutter.package_name }}

import cats.effect.IO
import io.circe.Json
import io.circe.syntax.*
import munit.CatsEffectSuite
import org.http4s.*
import org.http4s.circe.CirceEntityCodec.*
import org.http4s.implicits.*

class AppSuite extends CatsEffectSuite:
  private val app = ItemService.make.map(App.routes)

  private def call(req: Request[IO]) = app.flatMap(_.run(req))

  private def post(body: Json) = Request[IO](Method.POST, uri"/api/v1/items").withEntity(body)

  test("health reports status and version") {
    call(Request[IO](Method.GET, uri"/health")).flatMap { res =>
      assertEquals(res.status, Status.Ok)
      res.as[Json].map { body =>
        assertEquals(body.hcursor.get[String]("status"), Right("ok"))
        assertEquals(body.hcursor.get[String]("version"), Right(App.Version))
      }
    }
  }

  test("create then get an item") {
    for
      items <- ItemService.make
      routes = App.routes(items)
      created <- routes.run(post(Json.obj("name" -> "pen".asJson)))
      body <- created.as[Json]
      got <- routes.run(Request[IO](Method.GET, uri"/api/v1/items/1"))
      gotBody <- got.as[Json]
    yield
      assertEquals(created.status, Status.Created)
      assertEquals(body.hcursor.get[String]("name"), Right("pen"))
      assertEquals(got.status, Status.Ok)
      assertEquals(gotBody.hcursor.get[String]("name"), Right("pen"))
  }

  test("list returns created items") {
    for
      items <- ItemService.make
      routes = App.routes(items)
      _ <- routes.run(post(Json.obj("name" -> "a".asJson)))
      res <- routes.run(Request[IO](Method.GET, uri"/api/v1/items"))
      body <- res.as[List[Json]]
    yield assertEquals(body.size, 1)
  }

  test("blank name is unprocessable") {
    call(post(Json.obj("name" -> "  ".asJson))).map(res =>
      assertEquals(res.status, Status.UnprocessableContent)
    )
  }

  test("long name is unprocessable") {
    call(post(Json.obj("name" -> ("x" * 41).asJson))).map(res =>
      assertEquals(res.status, Status.UnprocessableContent)
    )
  }

  test("malformed body is a bad request") {
    call(post(Json.obj("other" -> 1.asJson))).map(res =>
      assertEquals(res.status, Status.BadRequest)
    )
  }

  test("unknown id is not found") {
    call(Request[IO](Method.GET, uri"/api/v1/items/999")).map(res =>
      assertEquals(res.status, Status.NotFound)
    )
  }

  test("non numeric id is not found") {
    call(Request[IO](Method.GET, uri"/api/v1/items/abc")).map(res =>
      assertEquals(res.status, Status.NotFound)
    )
  }
