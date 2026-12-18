---
title: 'GitHub - gofiber/fiber: ⚡️ Express inspired web framework written in Go · GitHub'
url: https://github.com/gofiber/fiber
site_name: github
content_file: github-github-gofiberfiber-express-inspired-web-framework
fetched_at: '2026-12-18T11:36:52.128933'
original_url: https://github.com/gofiber/fiber
author: gofiber
description: ⚡️ Express inspired web framework written in Go. Contribute to gofiber/fiber development by creating an account on GitHub.
---

main
Branches
Tags
Go to file
Code
Open more actions menu

## Latest commit

 

## History

9,305 Commits
9,305 Commits

## Folders and files

Name
Name
Last commit message
Last commit date
.github
.github
 
 
addon/
retry
addon/
retry
 
 
binder
binder
 
 
client
client
 
 
docs
docs
 
 
extractors
extractors
 
 
fibertest
fibertest
 
 
internal
internal
 
 
log
log
 
 
middleware
middleware
 
 
.cspell.json
.cspell.json
 
 
.editorconfig
.editorconfig
 
 
.gitattributes
.gitattributes
 
 
.gitignore
.gitignore
 
 
.golangci.yml
.golangci.yml
 
 
.markdownlint.yml
.markdownlint.yml
 
 
AGENTS.md
AGENTS.md
 
 
LICENSE
LICENSE
 
 
Makefile
Makefile
 
 
README.md
README.md
 
 
adapter.go
adapter.go
 
 
adapter_test.go
adapter_test.go
 
 
app.go
app.go
 
 
app_integration_test.go
app_integration_test.go
 
 
app_test.go
app_test.go
 
 
appconfig.go
appconfig.go
 
 
appconfig_test.go
appconfig_test.go
 
 
bind.go
bind.go
 
 
bind_fileheader_test.go
bind_fileheader_test.go
 
 
bind_test.go
bind_test.go
 
 
clientip.go
clientip.go
 
 
clientip_test.go
clientip_test.go
 
 
color.go
color.go
 
 
constants.go
constants.go
 
 
constraint.go
constraint.go
 
 
constraint_test.go
constraint_test.go
 
 
ctx.go
ctx.go
 
 
ctx_helpers_test.go
ctx_helpers_test.go
 
 
ctx_interface.go
ctx_interface.go
 
 
ctx_interface_gen.go
ctx_interface_gen.go
 
 
ctx_reclaim_test.go
ctx_reclaim_test.go
 
 
ctx_test.go
ctx_test.go
 
 
docs_structure_test.go
docs_structure_test.go
 
 
domain.go
domain.go
 
 
domain_test.go
domain_test.go
 
 
error.go
error.go
 
 
error_test.go
error_test.go
 
 
errors_internal.go
errors_internal.go
 
 
go.mod
go.mod
 
 
go.sum
go.sum
 
 
group.go
group.go
 
 
helpers.go
helpers.go
 
 
helpers_fuzz_test.go
helpers_fuzz_test.go
 
 
helpers_test.go
helpers_test.go
 
 
hooks.go
hooks.go
 
 
hooks_test.go
hooks_test.go
 
 
listen.go
listen.go
 
 
listen_test.go
listen_test.go
 
 
mount.go
mount.go
 
 
mount_test.go
mount_test.go
 
 
openapi.go
openapi.go
 
 
openapi_test.go
openapi_test.go
 
 
path.go
path.go
 
 
path_test.go
path_test.go
 
 
path_testcases_test.go
path_testcases_test.go
 
 
prefork.go
prefork.go
 
 
prefork_logger.go
prefork_logger.go
 
 
prefork_test.go
prefork_test.go
 
 
readonly.go
readonly.go
 
 
readonly_strict.go
readonly_strict.go
 
 
redirect.go
redirect.go
 
 
redirect_msgp.go
redirect_msgp.go
 
 
redirect_msgp_test.go
redirect_msgp_test.go
 
 
redirect_test.go
redirect_test.go
 
 
register.go
register.go
 
 
req.go
req.go
 
 
req_interface_gen.go
req_interface_gen.go
 
 
request_target_test.go
request_target_test.go
 
 
res.go
res.go
 
 
res_interface_gen.go
res_interface_gen.go
 
 
route_url_test.go
route_url_test.go
 
 
router.go
router.go
 
 
router_filter.go
router_filter.go
 
 
router_skip.go
router_skip.go
 
 
router_test.go
router_test.go
 
 
services.go
services.go
 
 
services_test.go
services_test.go
 
 
shared_state.go
shared_state.go
 
 
shared_state_test.go
shared_state_test.go
 
 
state.go
state.go
 
 
state_test.go
state_test.go
 
 
storage_interface.go
storage_interface.go
 
 
View all files

## Repository files navigation

Fiberis anExpressinspiredweb frameworkbuilt on top ofFasthttp, thefastestHTTP engine forGo. Designed toeasethings up forfastdevelopment withzero memory allocationandperformancein mind.

Tool Sponsors- supporting Fiber with free IDE licenses and AI credits

  
 

  
 

## ⚙️ Installation

Fiber requiresGo version1.26or higherto run. If you need to install or upgrade Go, visit theofficial Go download page. To start setting up your project, create a new directory for your project and navigate into it. Then, initialize your project with Go modules by executing the following command in your terminal:

go mod init github.com/your/repo

To learn more about Go modules and how they work, you can check out theUsing Go Modulesblog post.

After setting up your project, you can install Fiber with thego getcommand:

go get -u github.com/gofiber/fiber/v3

This command fetches the Fiber package and adds it to your project's dependencies.

## 🚚 Migrate

Coming from Fiberv2? TheFiber CLIcan migrate your project tov3for you. Install it, then run themigratecommand in your project's directory:

go install github.com/gofiber/cli/fiber@latest
fiber migrate --to v3

Review the changes and run your tests afterwards. Runfiber migrate --helpto see all options, and see themigration guidefor what changed inv3.

## ⚡️ Quickstart

The following web server responds with "Hello, World 👋!" on the root path. It shows the core concepts of Fiber: initializing an app, defining a route, and starting the server.

package
 main

import
 (
 
"log"

 
"github.com/gofiber/fiber/v3"

)

func
 
main
() {
 
// Initialize a new Fiber app

 
app
 
:=
 
fiber
.
New
()

 
// Define a route for the GET method on the root path '/'

 
app
.
Get
(
"/"
, 
func
(
c
 fiber.
Ctx
) 
error
 {
 
// Send a string response to the client

 
return
 
c
.
SendString
(
"Hello, World 👋!"
)
 })

 
// Start the server on port 3000

 
log
.
Fatal
(
app
.
Listen
(
":3000"
))
}

Run this Go program and visithttp://localhost:3000in your browser to see the message.

## Zero Allocation

Fiber is optimized forhigh-performance, meaning values returned fromfiber.Ctxarenotimmutable by default andwillbe reused across requests. As a rule of thumb, youmustonly use context values within the handler andmust notkeep any references. Once you return from the handler, any values obtained from the context will be reused in future requests. Visit ourdocumentationto learn more.

## 🤖 Benchmarks

These tests are performed byTechEmpower. If you want to see all the results, please visit ourWiki.

## 🎯 Features

* RobustRouting
* ServeStatic Files
* ExtremePerformance
* Low Memoryfootprint
* API Endpoints
* Middleware&Nextsupport
* Rapidserver-side programming
* Template Engines
* WebSocket Support
* Socket.io Support
* Server-Sent Events
* Rate Limiter
* And much more,explore Fiber

## 💡 Philosophy

New gophers that make the switch fromNode.jstoGoare dealing with a learning curve before they can start building their web applications or microservices. Fiber, as aweb framework, was created with the idea ofminimalismand follows theUNIX way, so that new gophers can quickly enter the world of Go with a warm and trusted welcome.

Fiber isinspiredby Express, the most popular web framework on the Internet. We combined theeaseof Express andraw performanceof Go. If you have ever implemented a web application in Node.js (using Express or similar), then many methods and principles will seemvery commonto you.

Welistento our users inissues, Discordchanneland all over the Internetto create afast,flexibleandfriendlyGo web framework foranytask,deadlineand developerskill! Just like Express does in the JavaScript world.

## ⚠️Limitations

* Due to Fiber's usage of unsafe, the library may not always be compatible with the latest Go version. Fiber v3 has been tested with Go version 1.26 or higher.
* Fiber automatically adapts commonnet/httphandler shapes when you register them on the router, and you can still use theadaptor middlewarewhen you need to bridge entire apps ornet/httpmiddleware.

### net/http compatibility

Fiber can run side by side with the standard library. The router accepts existingnet/httphandlers directly and even works with nativefasthttp.RequestHandlercallbacks, so you can plug in legacy endpoints without wrapping them manually:

package
 main

import
 (
 
"log"

 
"net/http"

 
"github.com/gofiber/fiber/v3"

)

func
 
main
() {
 
httpHandler
 
:=
 
http
.
HandlerFunc
(
func
(
w
 http.
ResponseWriter
, 
r
 
*
http.
Request
) {
 
if
 
_
, 
err
 
:=
 
w
.
Write
([]
byte
(
"served by net/http"
)); 
err
 
!=
 
nil
 {
 
panic
(
err
)
 }
 })

 
app
 
:=
 
fiber
.
New
()
 
app
.
Get
(
"/"
, 
httpHandler
)

 
// Start the server on port 3000

 
log
.
Fatal
(
app
.
Listen
(
":3000"
))
}

When you need to convert entire applications or reusenet/httpmiddleware chains, rely on theadaptor middleware. It converts handlers and middlewares in both directions and even lets you mount a Fiber app in anet/httpserver.

### Express-style handlers

Fiber also adapts Express-style callbacks that operate on the lightweightfiber.Reqandfiber.Reshelper interfaces. This lets you port middleware and route handlers from Express-inspired codebases while keeping Fiber's router features:

// Middleware with an error-returning next callback (3-argument). Register

// middleware before the routes it should run for: handlers run in order

app
.
Use
(
func
(
req
 fiber.
Req
, 
res
 fiber.
Res
, 
next
 
func
() 
error
) 
error
 {
 
if
 
req
.
IP
() 
==
 
"192.168.1.254"
 {
 
return
 
res
.
SendStatus
(
fiber
.
StatusForbidden
)
 }
 
return
 
next
()
})

// Middleware with a no-arg next callback (3-argument)

app
.
Use
(
func
(
req
 fiber.
Req
, 
res
 fiber.
Res
, 
next
 
func
()) {
 
if
 
req
.
Get
(
"X-Skip"
) 
==
 
"true"
 {
 
return
 
// stop the chain without calling next

 }
 
next
()
})

// Request/response handlers (2-argument)

app
.
Get
(
"/"
, 
func
(
req
 fiber.
Req
, 
res
 fiber.
Res
) 
error
 {
 
return
 
res
.
SendString
(
"Hello from Express-style handlers!"
)
})

Note:Adaptednet/httphandlers continue to operate with the standard-library semantics. They don't get access tofiber.Ctxfeatures and incur the overhead of the compatibility layer, so nativefiber.Handlercallbacks still provide the best performance.

## 👀 Examples

Listed below are some of the common examples. If you want to see more code examples, please visit ourRecipes repositoryor visit our hostedAPI documentation.

### 📖Basic Routing

package
 main

import
 (
 
"fmt"

 
"log"

 
"github.com/gofiber/fiber/v3"

)

func
 
main
() {
 
app
 
:=
 
fiber
.
New
()

 
// GET /api/register

 
app
.
Get
(
"/api/*"
, 
func
(
c
 fiber.
Ctx
) 
error
 {
 
msg
 
:=
 
fmt
.
Sprintf
(
"✋ %s"
, 
c
.
Params
(
"*"
))
 
return
 
c
.
SendString
(
msg
) 
// => ✋ register

 })

 
// GET /flights/LAX-SFO

 
app
.
Get
(
"/flights/:from-:to"
, 
func
(
c
 fiber.
Ctx
) 
error
 {
 
msg
 
:=
 
fmt
.
Sprintf
(
"💸 From: %s, To: %s"
, 
c
.
Params
(
"from"
), 
c
.
Params
(
"to"
))
 
return
 
c
.
SendString
(
msg
) 
// => 💸 From: LAX, To: SFO

 })

 
// GET /dictionary.txt

 
app
.
Get
(
"/:file.:ext"
, 
func
(
c
 fiber.
Ctx
) 
error
 {
 
msg
 
:=
 
fmt
.
Sprintf
(
"📃 %s.%s"
, 
c
.
Params
(
"file"
), 
c
.
Params
(
"ext"
))
 
return
 
c
.
SendString
(
msg
) 
// => 📃 dictionary.txt

 })

 
// GET /john/75

 
app
.
Get
(
"/:name/:age/:gender?"
, 
func
(
c
 fiber.
Ctx
) 
error
 {
 
msg
 
:=
 
fmt
.
Sprintf
(
"👴 %s is %s years old"
, 
c
.
Params
(
"name"
), 
c
.
Params
(
"age"
))
 
return
 
c
.
SendString
(
msg
) 
// => 👴 john is 75 years old

 })

 
// GET /john

 
app
.
Get
(
"/:name"
, 
func
(
c
 fiber.
Ctx
) 
error
 {
 
msg
 
:=
 
fmt
.
Sprintf
(
"Hello, %s 👋!"
, 
c
.
Params
(
"name"
))
 
return
 
c
.
SendString
(
msg
) 
// => Hello john 👋!

 })

 
log
.
Fatal
(
app
.
Listen
(
":3000"
))
}

#### 📖Route Naming

package
 main

import
 (
 
"encoding/json"

 
"fmt"

 
"log"

 
"github.com/gofiber/fiber/v3"

)

func
 
main
() {
 
app
 
:=
 
fiber
.
New
()

 
app
.
Get
(
"/api/*"
, 
func
(
c
 fiber.
Ctx
) 
error
 {
 
msg
 
:=
 
fmt
.
Sprintf
(
"✋ %s"
, 
c
.
Params
(
"*"
))
 
return
 
c
.
SendString
(
msg
) 
// => ✋ register

 }).
Name
(
"api"
)

 
route
 
:=
 
app
.
GetRoute
(
"api"
)

 
data
, 
_
 
:=
 
json
.
MarshalIndent
(
route
, 
""
, 
" "
)
 
fmt
.
Println
(
string
(
data
))
 
// Prints:

 
// {

 
// "params": [

 
// "*1"

 
// ],

 
// "method": "GET",

 
// "name": "api",

 
// "path": "/api/*"

 
// }

 
log
.
Fatal
(
app
.
Listen
(
":3000"
))
}

#### 📖Serving Static Files

package
 main

import
 (
 
"log"

 
"github.com/gofiber/fiber/v3"

 
"github.com/gofiber/fiber/v3/middleware/static"

)

func
 
main
() {
 
app
 
:=
 
fiber
.
New
()

 
// Serve static files from the "./public" directory

 
app
.
Get
(
"/*"
, 
static
.
New
(
"./public"
))
 
// => http://localhost:3000/js/script.js

 
// => http://localhost:3000/css/style.css

 
app
.
Get
(
"/prefix*"
, 
static
.
New
(
"./public"
))
 
// => http://localhost:3000/prefix/js/script.js

 
// => http://localhost:3000/prefix/css/style.css

 
// Serve a single file for any unmatched routes

 
app
.
Get
(
"*"
, 
static
.
New
(
"./public/index.html"
))
 
// => http://localhost:3000/any/path/shows/index.html

 
log
.
Fatal
(
app
.
Listen
(
":3000"
))
}

#### 📖Middleware & Next

package
 main

import
 (
 
"fmt"

 
"log"

 
"github.com/gofiber/fiber/v3"

)

func
 
main
() {
 
app
 
:=
 
fiber
.
New
()

 
// Middleware that matches any route

 
app
.
Use
(
func
(
c
 fiber.
Ctx
) 
error
 {
 
fmt
.
Println
(
"🥇 First handler"
)
 
return
 
c
.
Next
()
 })

 
// Middleware that matches all routes starting with /api

 
app
.
Use
(
"/api"
, 
func
(
c
 fiber.
Ctx
) 
error
 {
 
fmt
.
Println
(
"🥈 Second handler"
)
 
return
 
c
.
Next
()
 })

 
// GET /api/list

 
app
.
Get
(
"/api/list"
, 
func
(
c
 fiber.
Ctx
) 
error
 {
 
fmt
.
Println
(
"🥉 Last handler"
)
 
return
 
c
.
SendString
(
"Hello, World 👋!"
)
 })

 
log
.
Fatal
(
app
.
Listen
(
":3000"
))
}

📚 Show more code examples

### Views Engines

📖Config📖Engines📖Render

Fiber defaults to thehtml/templatewhen no view engine is set.

If you want to execute partials or use a different engine likeamber,handlebars,mustache, orpug, etc., check out ourTemplatepackage that supports multiple view engines.

package
 main

import
 (
 
"log"

 
"github.com/gofiber/fiber/v3"

 
"github.com/gofiber/template/pug/v3"

)

func
 
main
() {
 
// Initialize a new Fiber app with Pug template engine

 
app
 
:=
 
fiber
.
New
(fiber.
Config
{
 
Views
: 
pug
.
New
(
"./views"
, 
".pug"
),
 })

 
// Define a route that renders the "home.pug" template

 
app
.
Get
(
"/"
, 
func
(
c
 fiber.
Ctx
) 
error
 {
 
return
 
c
.
Render
(
"home"
, fiber.
Map
{
 
"title"
: 
"Homepage"
,
 
"year"
: 
1999
,
 })
 })

 
log
.
Fatal
(
app
.
Listen
(
":3000"
))
}

### Grouping Routes into Chains

📖Group

package
 main

import
 (
 
"log"

 
"github.com/gofiber/fiber/v3"

)

func
 
middleware
(
c
 fiber.
Ctx
) 
error
 {
 
log
.
Println
(
"Middleware executed"
)
 
return
 
c
.
Next
()
}

func
 
handler
(
c
 fiber.
Ctx
) 
error
 {
 
return
 
c
.
SendString
(
"Handler response"
)
}

func
 
main
() {
 
app
 
:=
 
fiber
.
New
()

 
// Root API group with middleware

 
api
 
:=
 
app
.
Group
(
"/api"
, 
middleware
) 
// /api

 
// API v1 routes

 
v1
 
:=
 
api
.
Group
(
"/v1"
, 
middleware
) 
// /api/v1

 
v1
.
Get
(
"/list"
, 
handler
) 
// /api/v1/list

 
v1
.
Get
(
"/user"
, 
handler
) 
// /api/v1/user

 
// API v2 routes

 
v2
 
:=
 
api
.
Group
(
"/v2"
, 
middleware
) 
// /api/v2

 
v2
.
Get
(
"/list"
, 
handler
) 
// /api/v2/list

 
v2
.
Get
(
"/user"
, 
handler
) 
// /api/v2/user

 
log
.
Fatal
(
app
.
Listen
(
":3000"
))
}

### Middleware Logger

📖Logger

package
 main

import
 (
 
"log"

 
"github.com/gofiber/fiber/v3"

 
"github.com/gofiber/fiber/v3/middleware/logger"

)

func
 
main
() {
 
app
 
:=
 
fiber
.
New
()

 
// Use Logger middleware

 
app
.
Use
(
logger
.
New
())

 
// Define routes

 
app
.
Get
(
"/"
, 
func
(
c
 fiber.
Ctx
) 
error
 {
 
return
 
c
.
SendString
(
"Hello, Logger!"
)
 })

 
log
.
Fatal
(
app
.
Listen
(
":3000"
))
}

### Cross-Origin Resource Sharing (CORS)

📖CORS

package
 main

import
 (
 
"log"

 
"github.com/gofiber/fiber/v3"

 
"github.com/gofiber/fiber/v3/middleware/cors"

)

func
 
main
() {
 
app
 
:=
 
fiber
.
New
()

 
// Use CORS middleware with default settings

 
app
.
Use
(
cors
.
New
())

 
// Define routes

 
app
.
Get
(
"/"
, 
func
(
c
 fiber.
Ctx
) 
error
 {
 
return
 
c
.
SendString
(
"CORS enabled!"
)
 })

 
log
.
Fatal
(
app
.
Listen
(
":3000"
))
}

Check CORS by passing any domain inOriginheader:

curl -H 
"
Origin: http://example.com
"
 --verbose http://localhost:3000

### Custom 404 Response

📖Custom 404 responses

package
 main

import
 (
 
"log"

 
"github.com/gofiber/fiber/v3"

 
"github.com/gofiber/fiber/v3/middleware/static"

)

func
 
main
() {
 
app
 
:=
 
fiber
.
New
()

 
// Define routes

 
app
.
Get
(
"/demo"
, 
func
(
c
 fiber.
Ctx
) 
error
 {
 
return
 
c
.
SendString
(
"This is a demo page!"
)
 })

 
app
.
Post
(
"/register"
, 
func
(
c
 fiber.
Ctx
) 
error
 {
 
return
 
c
.
SendString
(
"Registration successful!"
)
 })

 
app
.
Get
(
"/*"
, 
static
.
New
(
"./public"
))

 
// Middleware to handle 404 Not Found

 
app
.
Use
(
func
(
c
 fiber.
Ctx
) 
error
 {
 
return
 
c
.
SendStatus
(
fiber
.
StatusNotFound
) 
// => 404 "Not Found"

 })

 
log
.
Fatal
(
app
.
Listen
(
":3000"
))
}

### JSON Response

📖JSON

package
 main

import
 (
 
"log"

 
"github.com/gofiber/fiber/v3"

)

type
 
User
 
struct
 {
 
Name
 
string
 
`json:"name"`

 
Age
 
int
 
`json:"age"`

}

func
 
main
() {
 
app
 
:=
 
fiber
.
New
()

 
// Route that returns a JSON object

 
app
.
Get
(
"/user"
, 
func
(
c
 fiber.
Ctx
) 
error
 {
 
return
 
c
.
JSON
(
&
User
{
"John"
, 
20
})
 
// => {"name":"John", "age":20}

 })

 
// Route that returns a JSON map

 
app
.
Get
(
"/json"
, 
func
(
c
 fiber.
Ctx
) 
error
 {
 
return
 
c
.
JSON
(fiber.
Map
{
 
"success"
: 
true
,
 
"message"
: 
"Hi John!"
,
 })
 
// => {"success":true, "message":"Hi John!"}

 })

 
log
.
Fatal
(
app
.
Listen
(
":3000"
))
}

### WebSocket Upgrade

📖Websocket

package
 main

import
 (
 
"log"

 
"github.com/gofiber/contrib/v3/websocket"

 
"github.com/gofiber/fiber/v3"

)

func
 
main
() {
 
app
 
:=
 
fiber
.
New
()

 
// WebSocket route

 
app
.
Get
(
"/ws"
, 
websocket
.
New
(
func
(
c
 
*
websocket.
Conn
) {
 
defer
 
c
.
Close
()
 
// Without a limit, one message can be as large as the client wants:

 
// ReadMessage buffers all of it

 
c
.
SetReadLimit
(
64
 
<<
 
10
) 
// 64 KiB

 
for
 {
 
// Read message from client

 
mt
, 
msg
, 
err
 
:=
 
c
.
ReadMessage
()
 
if
 
err
 
!=
 
nil
 {
 
log
.
Println
(
"read:"
, 
err
)
 
break

 }
 
log
.
Printf
(
"recv: %q"
, 
msg
) 
// %q: a client message can carry line breaks and terminal escapes

 
// Write message back to client

 
err
 
=
 
c
.
WriteMessage
(
mt
, 
msg
)
 
if
 
err
 
!=
 
nil
 {
 
log
.
Println
(
"write:"
, 
err
)
 
break

 }
 }
 }))

 
log
.
Fatal
(
app
.
Listen
(
":3000"
))
 
// Connect via WebSocket at ws://localhost:3000/ws

}

### Server-Sent Events

📖More Info

package
 main

import
 (
 
"bufio"

 
"fmt"

 
"log"

 
"time"

 
"github.com/gofiber/fiber/v3"

)

func
 
main
() {
 
app
 
:=
 
fiber
.
New
()

 
// Server-Sent Events route

 
app
.
Get
(
"/sse"
, 
func
(
c
 fiber.
Ctx
) 
error
 {
 
c
.
Set
(
"Content-Type"
, 
"text/event-stream"
)
 
c
.
Set
(
"Cache-Control"
, 
"no-cache"
)

 
return
 
c
.
SendStreamWriter
(
func
(
w
 
*
bufio.
Writer
) {
 
var
 
i
 
int

 
for
 {
 
i
++

 
msg
 
:=
 
fmt
.
Sprintf
(
"%d - the time is %v"
, 
i
, 
time
.
Now
())
 
fmt
.
Fprintf
(
w
, 
"data: Message: %s
\n
\n
"
, 
msg
)
 
fmt
.
Println
(
msg
)

 
// Stop once the client is gone: a loop that ignores this error

 
// keeps its goroutine running after every disconnect

 
if
 
err
 
:=
 
w
.
Flush
(); 
err
 
!=
 
nil
 {
 
return

 }
 
time
.
Sleep
(
5
 
*
 
time
.
Second
)
 }
 })
 })

 
log
.
Fatal
(
app
.
Listen
(
":3000"
))
}

### Recover Middleware

📖Recover

package
 main

import
 (
 
"log"

 
"github.com/gofiber/fiber/v3"

 
"github.com/gofiber/fiber/v3/middleware/recover"

)

func
 
main
() {
 
app
 
:=
 
fiber
.
New
()

 
// Use Recover middleware to handle panics gracefully

 
app
.
Use
(
recover
.
New
())

 
// Route that intentionally panics

 
app
.
Get
(
"/"
, 
func
(
c
 fiber.
Ctx
) 
error
 {
 
panic
(
"normally this would crash your app"
)
 })

 
log
.
Fatal
(
app
.
Listen
(
":3000"
))
}

### Using Trusted Proxy

📖Config

package
 main

import
 (
 
"log"

 
"github.com/gofiber/fiber/v3"

)

func
 
main
() {
 
app
 
:=
 
fiber
.
New
(fiber.
Config
{
 
// Configure trusted proxies - WARNING: Only trust proxies you control

 
// Using TrustProxy: true with unrestricted IPs can lead to IP spoofing

 
TrustProxy
: 
true
,
 
TrustProxyConfig
: fiber.
TrustProxyConfig
{
 
// The address of your reverse proxy. Trusting whole private ranges lets

 
// any host in them, not only the proxy, set the client IP

 
Proxies
: []
string
{
"10.0.0.10"
},
 },
 
ProxyHeader
: 
fiber
.
HeaderXForwardedFor
,
 
// Resolve one client IP from the X-Forwarded-For chain instead of the raw header

 
EnableIPValidation
: 
true
,
 })

 
// Define routes

 
app
.
Get
(
"/"
, 
func
(
c
 fiber.
Ctx
) 
error
 {
 
return
 
c
.
SendString
(
"Trusted Proxy Configured!"
)
 })

 
log
.
Fatal
(
app
.
Listen
(
":3000"
))
}

## 🧬 Internal Middleware

Here is a list of middleware that are included within the Fiber framework.

Middleware

Description

adaptor

Converter for net/http handlers to/from Fiber request handlers.

basicauth

Provides HTTP basic authentication. It calls the next handler for valid credentials and 401 Unauthorized for missing or invalid credentials.

cache

Intercept and cache HTTP responses.

compress

Compression middleware for Fiber, with support for 
deflate
, 
gzip
, 
brotli
 and 
zstd
.

cors

Enable cross-origin resource sharing (CORS) with various options.

csrf

Protect from CSRF exploits.

deprecation

Marks routes as deprecated with the 
Deprecation
 (RFC 9745) and 
Sunset
 (RFC 8594) headers and their 
Link
 relations.

earlydata

Adds support for TLS 1.3's early data ("0-RTT") feature.

encryptcookie

Encrypt middleware which encrypts cookie values.

envvar

Expose environment variables with providing an optional config.

etag

Allows for caches to be more efficient and save bandwidth, as a web server does not need to resend a full response if the content has not changed.

expvar

Serves via its HTTP server runtime exposed variables in the JSON format.

favicon

Ignore favicon from logs or serve from memory if a file path is provided.

healthcheck

Liveness and Readiness probes for Fiber.

helmet

Helps secure your apps by setting various HTTP headers.

hostauthorization

Validates the Host header against a configurable allowlist, protecting against DNS rebinding attacks.

idempotency

Allows for fault-tolerant APIs where duplicate requests do not erroneously cause the same action performed multiple times on the server-side.

ipfilter

Admits or refuses requests by client IP address, against lists of addresses and CIDR ranges.

keyauth

Adds support for key based authentication.

limiter

Adds Rate-limiting support to Fiber. Use to limit repeated requests to public APIs and/or endpoints such as password reset.

logger

HTTP request/response logger.

openapi

Generates an OpenAPI specification from the registered routes and serves it with a Swagger UI page.

paginate

Extracts pagination parameters from query strings. Supports page-based, offset-based, and cursor-based pagination with multi-field sorting.

pprof

Serves runtime profiling data in pprof format.

proxy

Allows you to proxy requests to multiple servers.

recover

Recovers from panics anywhere in the stack chain and handles the control to the centralized ErrorHandler.

redirect

Redirect middleware.

requestid

Adds a request ID to every request.

responsetime

Measures request handling duration and writes it to a configurable response header.

rewrite

Rewrites the URL path based on provided rules. It can be helpful for backward compatibility or just creating cleaner and more descriptive links.

session

Session middleware. NOTE: This middleware uses our Storage package.

skip

Skip middleware that skips a wrapped handler if a predicate is true.

static

Static middleware for Fiber that serves static files such as 
images
, 
CSS
, and 
JavaScript
.

timeout

Adds a max time for a request and forwards to ErrorHandler if it is exceeded.

## 🧬 External Middleware

List of externally hosted middleware modules and maintained by theFiber team.

Middleware

Description

contrib

Third-party middlewares

storage

Premade storage drivers that implement the Storage interface, designed to be used with various Fiber middlewares.

template

This package contains 9 template engines that can be used with Fiber.

## 🕶️ Awesome List

For more articles, middlewares, examples, or tools, check ourawesome list.

## 👍 Contribute

If you want to sayThank Youand/or support the active development ofFiber:

1. Add aGitHub Starto the project.
2. Tweet about the projecton your 𝕏 (Twitter).
3. Write a review or tutorial onMedium,Dev.toor your personal blog.
4. Support the project by becoming aGitHub Sponsor.

## 💻 Development

Before you open a pull request, check your changes with the followingMakefilecommands:

* make help: Display available commands.
* make audit: Conduct quality checks.
* make benchmark: Benchmark code performance.
* make coverage: Generate test coverage report.
* make format: Automatically format code.
* make lint: Run lint checks.
* make test: Execute all tests.
* make tidy: Tidy dependencies.

## ☕ Supporters

Fiber is an open-source project that runs on donations to pay the bills, e.g., our domain name, GitBook, Netlify, and serverless hosting. If you want to support Fiber, please sponsor the organization via ⭐GitHub Sponsors.

### 📅 Monthly Sponsors

🔥 Fiber Guardian

☕ Fiber Supporter

🪴 Fiber Friend
 

### 🎁 One-time Sponsors

🪴 Fiber Friend

## 💻 Code Contributors

## ⭐️ Stargazers

## 🧾 License

Copyright (c) 2019-presentFennyandContributors.Fiberis free and open-source software licensed under theMIT License. Official logo was created byVic Shóstakand distributed underCreative Commonslicense (CC BY-SA 4.0 International).