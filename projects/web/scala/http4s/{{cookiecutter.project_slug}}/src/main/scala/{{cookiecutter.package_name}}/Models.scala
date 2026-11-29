package {{ cookiecutter.package_name }}

import io.circe.Codec

final case class Health(status: String, version: String) derives Codec.AsObject

final case class ItemCreate(name: String) derives Codec.AsObject

final case class Item(id: Int, name: String) derives Codec.AsObject

final case class ErrorBody(error: String) derives Codec.AsObject
