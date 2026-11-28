package {{ cookiecutter.package_name }}

import cats.effect.{IO, IOApp}
import com.comcast.ip4s.*
import org.http4s.ember.server.EmberServerBuilder

object Main extends IOApp.Simple:
  def run: IO[Unit] =
    for
      port <- IO(sys.env.get("PORT").flatMap(Port.fromString).getOrElse(port"8000"))
      items <- ItemService.make
      _ <- EmberServerBuilder
        .default[IO]
        .withHost(host"0.0.0.0")
        .withPort(port)
        .withHttpApp(App.routes(items))
        .build
        .useForever
    yield ()
