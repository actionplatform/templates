FROM ruby:{{ cookiecutter._ruby_version }}-slim AS build
WORKDIR /app
ENV BUNDLE_WITHOUT=development:test BUNDLE_FROZEN=1
RUN apt-get update \
 && apt-get install -y --no-install-recommends build-essential \
 && rm -rf /var/lib/apt/lists/*
COPY Gemfile Gemfile.lock ./
RUN bundle install \
 && rm -rf /usr/local/bundle/cache /usr/local/bundle/ruby/*/cache

FROM ruby:{{ cookiecutter._ruby_version }}-slim
WORKDIR /app
ENV RAILS_ENV=production PORT=8000 BUNDLE_WITHOUT=development:test BUNDLE_FROZEN=1
RUN useradd --system --uid 1000 --create-home app
COPY --from=build /usr/local/bundle /usr/local/bundle
COPY --chown=app:app . .
RUN mkdir -p tmp log && chown app:app tmp log
USER app
EXPOSE 8000
HEALTHCHECK --interval=30s --timeout=3s --start-period=20s CMD ruby -rnet/http -e "exit(Net::HTTP.get_response(URI('http://127.0.0.1:' + ENV['PORT'] + '/health')).is_a?(Net::HTTPSuccess) ? 0 : 1)"
CMD ["sh", "-c", "export SECRET_KEY_BASE=${SECRET_KEY_BASE:-$(ruby -rsecurerandom -e 'print SecureRandom.hex(64)')} && bin/rails db:prepare && exec bin/rails server -b 0.0.0.0 -p ${PORT}"]
