FROM sbtscala/scala-sbt:{{ cookiecutter._sbt_image_tag }} AS build
WORKDIR /app
COPY project ./project
COPY build.sbt build.sbt.lock ./
COPY .code_quality ./.code_quality
COPY src ./src
RUN sbt -batch stage

FROM eclipse-temurin:{{ cookiecutter._java_version }}-jre
RUN useradd --system --uid 10001 --no-create-home app
WORKDIR /app
COPY --from=build /app/target/universal/stage /app
ENV PORT=8000
EXPOSE 8000
USER 10001
ENTRYPOINT ["/app/bin/{{ cookiecutter.project_slug }}"]
