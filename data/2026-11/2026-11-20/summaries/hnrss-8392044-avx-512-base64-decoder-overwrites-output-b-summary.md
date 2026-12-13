---
title: 8392044: AVX-512 Base64 decoder overwrites output buffer on short padded tail by albertnetymk · Pull Request #32781 · openjdk/jdk · GitHub
url: https://github.com/openjdk/jdk/pull/32781
date: 2026-11-19
site: hnrss
model: llama3.2:1b
summarized_at: 2026-11-20T22:26:04.161559
---

# 8392044: AVX-512 Base64 decoder overwrites output buffer on short padded tail by albertnetymk · Pull Request #32781 · openjdk/jdk · GitHub

**AVX-512 Base64 Decoder Overwrites Output Buffer on Short Padded Tail**

**Key Points:**

* An AVX-512 base64 decoder in the `JVM` class `JVM` has a bug that causes it to overwrite the output buffer with invalid data on short padded tails.
* The bug triggers when the input length is less than 4 bytes (e.g., "A".repeat(64) + "=").
* A suggested fix is to early-return to Java if the length is less than 4.
* The bug has been reported and discussed in an OpenJDK Interim AI Policy thread.

**Summary:**

A bug has been identified in the `JVM` class `JVM` that causes it to overwrite the output buffer with invalid data on short padded tails. This bug triggers when the input length is less than 4 bytes (e.g., "A".repeat(64) + "="). The suggested fix is to early-return to Java if the length is less than 4.

**Structure:**

* Bullet points:
  * **Bug Description:** AVX-512 base64 decoder overwrites output buffer on short padded tail.
  * **Suggested Fix:** Early-return to Java if length is less than 4.
  * **Example:** "A".repeat(64) + "=" triggers the bug.
* Markdown table:

| Field | Description | Value |
| --- | --- | --- |
| Length | Input length | Less than 4 |
| Output | Output buffer | Overwritten with invalid data |

**Conclusion:**

The bug has been identified and discussed in an OpenJDK Interim AI Policy thread. A suggested fix has been proposed to early-return to Java if the length is less than 4. The bug has been reported and will be addressed in a future release.