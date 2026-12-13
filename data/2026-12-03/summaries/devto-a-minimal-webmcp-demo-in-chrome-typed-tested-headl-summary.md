---
title: A Minimal WebMCP Demo in Chrome: Typed, Tested Headless, and Driven by an Agent - DEV Community
url: https://dev.to/gde/a-minimal-webmcp-demo-in-chrome-typed-tested-headless-and-driven-by-an-agent-109e
date: 2026-11-29
site: devto
model: llama3.2:1b
summarized_at: 2026-12-03T06:10:42.892862
---

# A Minimal WebMCP Demo in Chrome: Typed, Tested Headless, and Driven by an Agent - DEV Community

**WebMCP Demo in Chrome: A Step-by-Step Guide**

**Introduction**

This article provides a detailed explanation of how to set up, validate, and test a minimal WebMCP page in Chrome 158 using the three tools released by the Chrome WebMCP team: `webmcp-types`, `webmcp-extension`, and `webmcp-evals`.

**Setting Up WebMCP**

To run the demo, follow these steps:

1. Clone the `github.com/xbill9/webmcp-mvp` repository.
2. Create a new file called `index.html` in the `index` directory.
3. Add the necessary JavaScript files, including the imperative tools, read-only annotation, error path, and declarative form tool.
4. Configure the WebMCP setup in the `index.html` file.

**Testing the WebMCP Page**

To test the WebMCP page, follow these steps:

1. Verify that the page passes the headless test and smoke test without any model or API key.
2. Open a Chrome window with WebMCP enabled and the agent extension loaded.
3. Switch the page to the "To-Do" page and run the four imperative tools.
4. Pass each tool's handler against its own schema using the `webmcp-types` API.
5. Test the declarative form API by running the `SubmitEvent` and `respondWith` event.
6. Verify that the page computes the correct count of open items.

**Testing with Permissions**

To test the page with permissions, follow these steps:

1. Create a new file called `read-only.html` in the `index` directory.
2. Add the necessary JavaScript files, including the read-only annotation.
3. Configure the WebMCP setup in the `read-only.html` file.
4. Open a Chrome window with WebMCP enabled and the agent extension loaded.
5. Switch the page to the "To-Do" page and run the four imperative tools.
6. Pass each tool's handler against its own schema using the `webmcp-types` API.
7. Test the declarative form API by running the `SubmitEvent` and `respondWith` event.
8. Verify that the page computes the correct count of open items.

**Testing with Chrome Flags**

To test the page with Chrome flags, follow these steps:

1. Open the Chrome flags page in Chrome.
2. Enable the following flags:
	* `enable-webmcp-testing`
	* `prompt-api-tool-use`
	* `profile`
3. Open a Chrome window with WebMCP enabled and the agent extension loaded.
4. Switch the page to the "To-Do" page and run the four imperative tools.
5. Pass each tool's handler against its own schema using the `webmcp-types` API.
6. Test the declarative form API by running the `SubmitEvent` and `respondWith` event.
7. Verify that the page computes the correct count of open items.

**Conclusion**

In this article, we provided a step-by-step guide to setting up, validating, and testing a minimal WebMCP page in Chrome 158 using the three tools released by the Chrome WebMCP team. By following the instructions in this article, you can create a robust and reliable WebMCP page that can be used for various purposes, including testing and development.