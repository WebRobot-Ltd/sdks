# WebRobot SDKs

Official clients for the [WebRobot](https://www.webrobot.eu) API, generated from its
[API description](https://api.webrobot.eu/api/openapi.json). Current version: **2.0.1**.

| Language | Folder | Install |
| --- | --- | --- |
| Python 3.10+ | [python-sdk](python-sdk/README.md) | `pip install git+https://github.com/WebRobot-Ltd/webrobot-python-sdk` |
| TypeScript, Node.js 18+ | [typescript-sdk](typescript-sdk/README.md) | `npm install github:WebRobot-Ltd/webrobot-nodejs-sdk` |
| PHP 8.1+ | [php-sdk](php-sdk/README.md) | from this repository, see its README |
| Go | [go-sdk](go-sdk/README.md) | `go get github.com/WebRobot-Ltd/sdks/go-sdk@master` |

For Java and Scala use [webrobot-sdk](https://github.com/WebRobot-Ltd/webrobot-sdk); for the terminal,
[WebRobot-CLI](https://github.com/WebRobot-Ltd/WebRobot-CLI).

## Sign in

Create an API key in the [console](https://www.webrobot.eu), under **API keys**, and pass it as `key_id:secret`.
Each SDK's README has a first call to copy. With plain HTTP:

```bash
curl -H "X-API-Key: $WEBROBOT_API_KEY" https://api.webrobot.eu/api/webrobot/api/projects
```

## Regenerate

```bash
./generate-sdks.sh 2.0.1
WEBROBOT_API_KEY=... python3 test-python-sdk.py
```

`prepare-spec.py` completes the live description before the clients are generated: how to sign in, answers without a
fixed shape, file uploads, names that clash in some languages.

## Help

[Documentation](https://docs.webrobot.eu) · [Report a problem](https://github.com/WebRobot-Ltd/sdks/issues) · [MIT license](LICENSE)
