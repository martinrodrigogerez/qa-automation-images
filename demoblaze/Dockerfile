FROM mcr.microsoft.com/dotnet/sdk:10.0 AS build
WORKDIR /src
COPY DemoBlazeAutomation.csproj packages.lock.json ./
RUN dotnet restore --locked-mode
# Restore the locked test host and adapters, then install the compiled test suite.
RUN dotnet build -c Release --no-restore -o /out -p:DebugType=None
COPY DemoBlazeAutomation.dll /out/
FROM mcr.microsoft.com/dotnet/sdk:10.0 AS sdk
FROM debian:trixie-slim AS runner
RUN apt-get update && apt-get install -y --no-install-recommends \
    ca-certificates chromium chromium-driver fonts-liberation libicu76 libssl3t64 libgssapi-krb5-2 zlib1g \
    && rm -rf /var/lib/apt/lists/*
COPY --from=sdk /usr/share/dotnet /usr/share/dotnet
ENV DOTNET_ROOT=/usr/share/dotnet PATH="/usr/share/dotnet:${PATH}" \
    DOTNET_CLI_TELEMETRY_OPTOUT=1 DOTNET_NOLOGO=1 \
    CHROMEDRIVER_DIR=/usr/bin QA_CONTAINER=true HOME=/tmp
WORKDIR /qa
COPY --from=build --chown=nobody:nogroup /out/ ./
RUN chown nobody:nogroup /qa
USER nobody
ENTRYPOINT ["dotnet", "vstest", "DemoBlazeAutomation.dll", "--TestAdapterPath:.", "--Logger:console;verbosity=normal"]
