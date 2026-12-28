# Two stages, the same shape for every language: the build image assembles the app with ap-build,
# the runtime image runs it. The app serves HTTP on $PORT.
{%- set lang = "java" if cookiecutter.language in ["java", "kotlin"] else cookiecutter.language %}
{%- set version = {"python": "3.14", "node": "26", "go": "1.27", "java": "25", "ruby": "4.0", "php": "8.5", "rust": "1.100", "csharp": "10.0"}.get(lang) %}
{%- if version %}
{%- set arg = lang|upper ~ "_VERSION" %}
# The language version: every build/runtime image exists per version (see actionplatform/images-base versions.json).
ARG {{ arg }}={{ version }}
FROM ghcr.io/actionplatform/build-{{ lang }}:${ {{- arg -}} } AS build
WORKDIR /w
COPY . .
RUN AP_ARCH=$(case "$(uname -m)" in aarch64|arm64) echo arm64 ;; *) echo x86_64 ;; esac) AP_ARTIFACTS=/out AP_LANGUAGE={{ cookiecutter.language }} ap-build package

FROM ghcr.io/actionplatform/runtime-{{ lang }}:${ {{- arg -}} }
WORKDIR /app
COPY --from=build /out /app
ENV PORT=8000
EXPOSE 8000
{%- if cookiecutter.language == "python" %}
ENV PYTHONPATH=/app
CMD ["-m", "uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]
{%- elif cookiecutter.language == "node" %}
CMD ["dist/server.js"]
{%- elif cookiecutter.language in ["go", "php", "rust", "csharp"] %}
ENTRYPOINT ["/app/bootstrap"]
{%- elif cookiecutter.language == "ruby" %}
CMD ["bundle", "exec", "rackup", "-s", "webrick", "-o", "0.0.0.0", "-p", "8000"]
{%- else %}
CMD ["-jar", "/app/app.jar", "--server.port=8000"]
{%- endif %}
{%- else %}
FROM busybox
RUN echo "docker has no default Dockerfile for {{ cookiecutter.language }}: add a Dockerfile to the app" && exit 1
{%- endif %}
