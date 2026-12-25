#!/bin/bash
# Regenerate the four clients from the live API description. Needs Java 11+, python3 and curl.
# usage: ./generate-sdks.sh <version>
set -euo pipefail
cd "$(dirname "$0")"
VERSION="${1:?usage: ./generate-sdks.sh <version>}"
GENERATOR=7.17.0
JAR="${TMPDIR:-/tmp}/openapi-generator-cli-$GENERATOR.jar"
LIVE="$(mktemp)"; trap 'rm -f "$LIVE"' EXIT

[ -f "$JAR" ] || curl -fsSL -o "$JAR" "https://repo1.maven.org/maven2/org/openapitools/openapi-generator-cli/$GENERATOR/openapi-generator-cli-$GENERATOR.jar"
curl -fsSL https://api.webrobot.eu/api/openapi.json -o "$LIVE"
python3 prepare-spec.py "$LIVE" openapi.json      # what the description leaves out or says in a way generators misread

generate() {  # generator, folder, repository, options
    rm -rf "$2"
    java -jar "$JAR" generate -i openapi.json -g "$1" -o "$2" --skip-validate-spec \
        --git-user-id WebRobot-Ltd --git-repo-id "$3" --additional-properties="$4" >/dev/null
    echo "$2 $VERSION"
}
generate python           python-sdk     webrobot-python-sdk "packageName=webrobot,projectName=webrobot,packageVersion=$VERSION"
generate typescript-fetch typescript-sdk webrobot-nodejs-sdk "npmName=@webrobot/sdk,npmVersion=$VERSION,supportsES6=true"
generate php              php-sdk        sdks                "composerPackageName=webrobot/sdk,invokerPackage=WebRobot,artifactVersion=$VERSION"
generate go               go-sdk         sdks/go-sdk         "packageName=webrobot,packageVersion=$VERSION"
python3 raise-minimums.py .   # no dependency with known vulnerabilities
python3 write-readmes.py .

echo "Next: WEBROBOT_API_KEY=... python3 test-python-sdk.py, then copy python-sdk and typescript-sdk to their own repositories."
