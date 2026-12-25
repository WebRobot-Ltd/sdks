"""Write the README of each generated client: install, API key, first call, then the generated list of operations."""
import re
import sys
KEY="""## Your API key

Create it in the [WebRobot console](https://www.webrobot.eu), under **API keys**. It is written as `key_id:secret`.
Keep it out of your code: the examples read it from the `WEBROBOT_API_KEY` environment variable.
"""
END="""
## Good to know

- Every operation of the [WebRobot API](https://docs.webrobot.eu) is a method of `DefaultApi`: projects, pipelines and
  jobs, datasets and SQL, agents, schedules, vertical apps, fine-tuning and model serving, credits.
- The client is generated from the [API description](https://api.webrobot.eu/api/openapi.json). Please don't edit it by
  hand: report a problem in [WebRobot-Ltd/sdks](https://github.com/WebRobot-Ltd/sdks/issues).
- Some operations start machines or model runs that you pay for. Their prices are in the console.

### Coming from 1.x

Version 2.0.0 follows the current API, which has about three times as many operations. The `datasets-legacy` operations
are gone, a few methods have a new name, and answers without a fixed shape are returned as plain JSON values.
"""
T={}
T['python-sdk']=("Python","""```bash
pip install git+https://github.com/WebRobot-Ltd/webrobot-python-sdk
```

Python 3.10 or later.
""","""```python
import os
import webrobot

config = webrobot.Configuration(api_key={"ApiKey": os.environ["WEBROBOT_API_KEY"]})

with webrobot.ApiClient(config) as client:
    api = webrobot.DefaultApi(client)
    for project in api.get_all_projects():
        print(project)
```
""")
T['typescript-sdk']=("TypeScript and Node.js","""```bash
npm install github:WebRobot-Ltd/webrobot-nodejs-sdk
```

Node.js 18 or later (it uses the built-in `fetch`).
""","""```typescript
import { Configuration, DefaultApi } from "@webrobot/sdk";

const api = new DefaultApi(new Configuration({ apiKey: process.env.WEBROBOT_API_KEY }));

const projects = await api.getAllProjects();
console.log(projects);
```
""")
T['php-sdk']=("PHP","""Clone [WebRobot-Ltd/sdks](https://github.com/WebRobot-Ltd/sdks) next to your project, then:

```bash
composer config repositories.webrobot path ../sdks/php-sdk
composer require webrobot/sdk:@dev
```

PHP 8.1 or later.
""","""```php
<?php
require 'vendor/autoload.php';

$config = WebRobot\\Configuration::getDefaultConfiguration()
    ->setApiKey('X-API-Key', getenv('WEBROBOT_API_KEY'));
$api = new WebRobot\\Api\\DefaultApi(new GuzzleHttp\\Client(), $config);

print_r($api->getAllProjects());
```
""")
T['go-sdk']=("Go","""```bash
go get github.com/WebRobot-Ltd/sdks/go-sdk@master
```
""","""```go
package main

import (
	"context"
	"fmt"
	"os"

	webrobot "github.com/WebRobot-Ltd/sdks/go-sdk"
)

func main() {
	client := webrobot.NewAPIClient(webrobot.NewConfiguration())
	ctx := context.WithValue(context.Background(), webrobot.ContextAPIKeys,
		map[string]webrobot.APIKey{"ApiKey": {Key: os.Getenv("WEBROBOT_API_KEY")}})

	projects, _, err := client.DefaultAPI.GetAllProjects(ctx).Execute()
	fmt.Println(projects, err)
}
```
""")
root = sys.argv[1]
for d, (n, i, e) in T.items():
    path = f"{root}/{d}/README.md"
    old = open(path).read()
    m = re.search(r"^## (Documentation|Documentation for API Endpoints|API Endpoints)$(.*?)(?=^## (Author|About|About this package|Tests|Documentation for Utility Methods)$)", old, re.M | re.S)
    assert m, f"{path}: list of operations not found"
    open(path, "w").write(f"# WebRobot SDK for {n}\n\nThe official client for the [WebRobot](https://www.webrobot.eu) API.\n\n"
                          f"## Install\n\n{i}\n{KEY}\n## First call\n\n{e}{END}\n## All operations\n{m.group(2).rstrip()}\n")
