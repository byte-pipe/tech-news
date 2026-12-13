---
title: GitHub - grafana/loki: Like Prometheus, but for logs. · GitHub
url: https://github.com/grafana/loki
date: 
site: github
model: llama3.2:1b
summarized_at: 2026-12-09T06:13:37.385748
---

# GitHub - grafana/loki: Like Prometheus, but for logs. · GitHub

Here is a concise and informative summary of the text passage:

**Overview of Loki**

Loki is a log aggregation system inspired by Prometheus, designed to be cost-effective and easy to operate. It stores log data in a compressed, unstructured format and indexes logs using a set of labels.

**Key Features**

* No full-text indexing, instead storing logs in a compressed format
* Uses same labels for log streams as Prometheus
* Seamless switching between metrics and logs using the same labels
* Supports Kubernetes Pod logs with automatic metadata scraping and indexing

**Components of Loki**

* Alloyis agent: gathers logs and sends them to Loki
* Loki: stores logs and processes queries
* Grafana: queries and displays logs

**Comparison to Prometheus**

* Loki has a multidimensional label-based approach to indexing
* Focuses on logs instead of metrics
* Deliver logs quickly and efficiently

**Comparison to other systems**

* Loki is simpler to operate and cheaper to run than other log aggregation systems
* Indexing and querying are handled in a single binary system, with no dependencies

**Conclusion**

Loki is a cost-effective and easy-to-operate log aggregation system that provides a multidimensional label-based approach to indexing and seamless switching between metrics and logs.