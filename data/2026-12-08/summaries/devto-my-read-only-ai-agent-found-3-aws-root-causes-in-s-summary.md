---
title: My read-only AI agent found 3 AWS root causes in seconds. Then I learned why it was never wrong. - DEV Community
url: https://dev.to/aws-builders/my-read-only-ai-agent-found-3-aws-root-causes-in-seconds-then-i-learned-why-it-was-never-wrong-1odd
date: 2026-12-02
site: devto
model: llama3.2:1b
summarized_at: 2026-12-08T07:23:56.395025
---

# My read-only AI agent found 3 AWS root causes in seconds. Then I learned why it was never wrong. - DEV Community

Here is a concise and informative summary of the article:

**Key Points:**

* A read-only AI agent was used to investigate three AWS CloudWatch alarms simultaneously, including an SQS queue, an AWS Step Functions workflow, and an AWS Lambda function.
* The agent found the root cause of each alarm in approximately 2.1-6.4 seconds, with the SQS alarm having no error or log, and the Lambda function having an AccessDeniedException.
* The agent was able to diagnose outages and name a single root cause for each incident, which was later confirmed by a human.
* The agent's output was a GitHub issue ticket with the root cause and proposed fix.

**Analysis:**

* The article highlights the limitations of relying solely on AI for incident investigation, which can lead to false positives or missed issues.
* The use of a read-only AI agent allows for more comprehensive and accurate investigation, as it is not limited by the capabilities of the underlying AWS services.
* The article showcases the importance of human oversight and approval in incident investigation, which ensures that the root cause is accurately identified and the proposed fix is validated.

**Architecture:**

* The article provides a high-level overview of the architecture used for incident investigation, including the use of three AWS services (SQS, Step Functions, and Lambda) and the read-only AI agent.
* The agent runs as an IAM user with the necessary permissions to diagnose and propose fixes.

**Conclusion:**

* The article demonstrates the value of using a read-only AI agent for incident investigation, which can help to identify root causes and propose effective fixes.
* The importance of human oversight and approval in incident investigation is highlighted, ensuring that the root cause is accurately identified and the proposed fix is validated.