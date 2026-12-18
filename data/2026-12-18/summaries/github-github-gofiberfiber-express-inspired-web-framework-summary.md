---
title: GitHub - gofiber/fiber: ⚡️ Express inspired web framework written in Go · GitHub
url: https://github.com/gofiber/fiber
date: 
site: github
model: gemma3:12b
summarized_at: 2026-12-18T11:40:12.821979
---

# GitHub - gofiber/fiber: ⚡️ Express inspired web framework written in Go · GitHub

# GitHub Repository: gofiber/fiber - Express-Inspired Web Framework in Go

This document summarizes the GitHub repository for Fiber, a web framework written in Go, inspired by Express.

## Overview

*   **Purpose:** Fiber is a web framework built on top of FastHTTP, designed for fast development with performance in mind. It aims to provide an Express-like experience for Go developers.
*   **Key Features:**
    *   Robust Routing
    *   Serving Static Files
    *   Extreme Performance & Low Memory Footprint
    *   API Endpoints
    *   Middleware & Next Support
    *   Rapid Server-Side Programming
    *   Template Engines
    *   WebSocket & Socket.io Support
    *   Server-Sent Events
    *   Rate Limiter
*   **Philosophy:** Fiber seeks to ease the transition for developers familiar with Node.js/Express into Go development, emphasizing minimalism and a welcoming experience.

## Installation & Migration

*   **Go Version:** Requires Go version 1.26 or higher.
*   **Installation:** Use `go get -u github.com/gofiber/fiber/v3`.
*   **Migration from v2:**  The Fiber CLI (`fiber migrate`) can automate the migration process to v3. Review changes and run tests afterward.

## Quickstart Example

A simple "Hello, World 👋!" server can be created with the following code:

```go
package main

import (
	"log"
	"github.com/gofiber/fiber/v3"
)

func main() {
	app := fiber.New()
	app.Get("/", func(c fiber.Ctx) error {
		return c.SendString("Hello, World 👋!")
	})
	log.Fatal(app.Listen(":3000"))
}
```

## Key Considerations

*   **Zero Allocation:** Fiber is optimized for performance, with context values being reused across requests.  Developers should avoid retaining references to these values.
*   **Limitations:**
    *   Potential compatibility issues with the very latest Go versions due to Fiber's use of unsafe.
    *   Fiber adapts common `net/http` handler shapes and provides an adaptor middleware for bridging entire apps or `net/http` middleware.

## Repository Structure

The repository contains the following:

*   **Core Components:** Includes files for app initialization, routing, middleware, error handling, and more.
*   **Tests:** Extensive test suite covering various functionalities.
*   **Documentation:**  Documentation files and examples.
*   **Tools:**  Includes tools like the Fiber CLI for migration and other utilities.
*   **Miscellaneous:**  Files related to project configuration, build processes, and licensing.



## Benchmarks

Fiber's performance is tracked through TechEmpower benchmarks, with results available on the project's Wiki.