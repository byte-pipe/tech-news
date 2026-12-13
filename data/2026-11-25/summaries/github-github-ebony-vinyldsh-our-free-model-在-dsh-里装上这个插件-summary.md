---
title: GitHub - Ebony-Vinyl/dsh-our-free-model: 在 dsh 里装上这个插件即可，无需登录、注册或填 API Key，就能使用包括 DeepSeek V4.1 Flash、Kimi K3 在内的前沿模型——完全免费，不限量。 All you do is install...
url: https://github.com/Ebony-Vinyl/dsh-our-free-model
date: 
site: github
model: llama3.2:1b
summarized_at: 2026-11-25T06:11:26.852445
---

# GitHub - Ebony-Vinyl/dsh-our-free-model: 在 dsh 里装上这个插件即可，无需登录、注册或填 API Key，就能使用包括 DeepSeek V4.1 Flash、Kimi K3 在内的前沿模型——完全免费，不限量。 All you do is install...

**GitHub - Ebony-Vinyl/dsh-our-free-model: 一个免费的前沿模型插件**

**简介**

该插件允许在 dsh（Docker Swarm）上使用免费的前沿模型，无需登录、注册或填写 API Key。 models 清单可以按响应体形状判定，并将已嗅探的字节重新注入流，保证正确的模型使用。

**使用流程**

1. 安装插件：在 dsh 中安装插件。
2. 使用模型清单：模型清单将自动更新，通过响应体形状判定可行。
3. 使用实时推送：在仓库中编辑 JSON，并推送后，所有已安装实例最迟在一个轮询周期内收到。
4. 使用应用内升级：设置页一键升级，下载 → SHA-256 校验 → 备份 → 原子替换 → 校验回读 → 热重载。
5. 使用热重载：升级与代码变更即时生效，无需重启应用。
6. 使用按响应体形状判定流式响应：网关在高负载下会以 application/json 的 content-type 返回完整的 SSE 帆序列。

**优势**

* 免费的前沿模型，无需登录、注册或填写 API Key。
* models 清单可以按响应体形状判定，并将已嗅探的字节重新注入流。
* 实时推送，所有已安装实例最迟在一个轮询周期内收到。
* 应用内升级，设置页一键升级。

**限制**

* 不依赖浏览器界面，插件仅将 llm 作为硬依赖。
* 用量看板，数据全部留在本机。
* EAC 渠道由项目维护者提供，使用兼容宿主时，登录 GitHub 并给本仓库点 Star 即可解锁。