FROM debian:bookworm-slim
RUN --mount=type=cache,target=/var/cache/apt,sharing=locked \
    --mount=type=cache,target=/var/lib/apt/lists,sharing=locked \
    rm -f /etc/apt/apt.conf.d/docker-clean && \
    apt-get -o Acquire::Retries=5 update && \
    apt-get -o Acquire::Retries=5 install -y --no-install-recommends ca-certificates chromium chromium-driver fonts-liberation openjdk-17-jre-headless
ENV QA_CONTAINER=true
WORKDIR /qa
COPY lib/ lib/
ADD tests.tar.gz ./
RUN mkdir -p src/main/resources/configfiles src/reports && printf '%s\n' 'testurl=https://www.saucedemo.com' 'validUser=standard_user' 'validPass=secret_sauce' 'invalidUser=invalid_demo' 'invalidPass=invalid_demo' 'emptyField=' > src/main/resources/configfiles/config.properties
RUN chown -R nobody:nogroup /qa
ENV HOME=/tmp
USER nobody
ENTRYPOINT ["java", "-Duser.home=/tmp", "-Dwebdriver.chrome.driver=/usr/bin/chromedriver", "-cp", "classes:lib/*", "org.testng.TestNG", "-verbose", "2", "local.xml"]
