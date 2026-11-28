FROM mcr.microsoft.com/dotnet/sdk:{{ cookiecutter._dotnet_version }} AS build
WORKDIR /src
COPY Directory.Build.props ./
COPY src/App/App.csproj src/App/packages.lock.json src/App/
RUN dotnet restore src/App/App.csproj --locked-mode
COPY src src
RUN dotnet publish src/App/App.csproj -c Release -o /out --no-restore

FROM mcr.microsoft.com/dotnet/aspnet:{{ cookiecutter._dotnet_version }}
WORKDIR /app
COPY --from=build /out .
ENV PORT=8000
EXPOSE 8000
USER $APP_UID
ENTRYPOINT ["dotnet", "App.dll"]
