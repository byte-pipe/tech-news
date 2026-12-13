---
title: AWS IAM Credential Broker, Without Giving an Agent the Keys | Christian Posta
url: https://blog.christianposta.com/aws-iam-credential-broker-without-giving-the-agent-the-keys
date: 2026-12-08
site: tldr
model: llama3.2:1b
summarized_at: 2026-12-08T07:24:13.021141
---

# AWS IAM Credential Broker, Without Giving an Agent the Keys | Christian Posta

**AWS IAM Credential Broker: A Step-by-Step Guide**

**Overview**

AWS has made significant progress in AI agent identity and credential management, introducing a Credential Broker that streamlines the process of acquiring and refreshing credentials. However, this feature has a major flaw: it hands sensitive credentials directly to the agent without proper protection.

**The Problem**

The Credential Broker, currently in public preview, obtains, refreshes, and vaults credentials for agents and workloads on AWS. However, by default, it hands over sensitive credentials like API keys and access tokens to the agent, which is unacceptable. This approach compromises security and may lead to credential disclosure.

**The Solution**

To address this issue, we need to introduce a gateway between the Credential Broker and the agent. This gateway will:

1. Acquire credentials from the broker
2. Handle the agent's IAM role and identity
3. Inject the credentials into the agent

**Available Models**

There are two models available:

1. **Model 2**: The gateway calls the broker under its own role, with the agent's identity passed as an IAM session tag.
2. **Model 5b**: The gateway has no AWS credentials, signs the broker request, and sends it through a private endpoint only accessible by the gateway.

**What the Credential Broker Offers**

The Credential Broker provides:

* OAuth access tokens from client credentials
* Authorization code (3LO) flows
* Token exchange (OBO) flows
* Long-lived static API keys

**Putting it All Together**

Here's a simple reference architecture for Model 2:

1. Create a pool and add provider instances (OAuth client for Cognito/Okta/Entra/Salesforce, API key for some search API, etc.)
2. Grant IAM principals the `credentialbroker:GetOAuthToken` or `credentialbroker:GetApiKey` permission.
3. Use the pool to acquire credentials and grant the required permissions.

**Key Takeaways**

* Don't use the Credential Broker to hand over sensitive credentials to the agent.
* Introduce a gateway to protect credentials and inject them into the agent.
* Explore alternative models, such as Model 5b, for better security.

**Code Example**

Here's a simple example of using the Model 2 gateway:
```yml
from agentgateway.models import Model2

# Create a pool
pool = Model2()

# Acquire credentials and grant permissions
credentials = pool.acquire_credentials()
provider_instance = pool.add_provider('Cognito/Okta/Entra/Salesforce')
provider_instance.grant_permissions('credentialbroker:GetOAuthToken')

# Inject the credentials into the agent
# ...
```