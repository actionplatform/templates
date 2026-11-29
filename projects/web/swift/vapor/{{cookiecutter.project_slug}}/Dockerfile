FROM swift:{{ cookiecutter._swift_version }}-noble AS build
WORKDIR /build
COPY Package.swift Package.resolved ./
RUN swift package resolve
COPY Sources ./Sources
COPY Tests ./Tests
RUN swift build -c release --static-swift-stdlib \
    && mkdir /staging \
    && cp "$(swift build -c release --show-bin-path)/App" /staging/App

FROM ubuntu:noble
RUN apt-get update \
    && apt-get install -y --no-install-recommends ca-certificates tzdata \
    && rm -rf /var/lib/apt/lists/* \
    && useradd --system --uid 10001 --home-dir /app --no-create-home vapor
WORKDIR /app
COPY --from=build --chown=vapor:vapor /staging/App /app/App
ENV PORT=8000
EXPOSE 8000
USER vapor
ENTRYPOINT ["/app/App"]
CMD ["serve"]
