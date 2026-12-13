---
title: HCSEC-2026-64 - Security Update Regarding HashiCorp CI Systems - Security - HashiCorp Discuss
url: https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844
date: 2026-12-08
site: hackernews_api
model: llama3.2:1b
summarized_at: 2026-12-09T06:13:26.703424
---

# HCSEC-2026-64 - Security Update Regarding HashiCorp CI Systems - Security - HashiCorp Discuss

# HCSEC-2026-64 - Security Update Regarding HashiCorp CI Systems

## Summary

On December 5, 2026, HashiCorp identified potentially malicious activity involving its continuous integration (CI) systems. The company initiated an investigation and took steps to contain the activity. The investigation includes assessing unauthorized access to credentials used in software build, signing, and distribution processes, and potential impacts on products and distribution processes.

## Key Points

* HashiCorp identified malicious activity involving its CI systems on December 5, 2026
* Investigation includes assessing unauthorized access to credentials and potential impacts
* No evidence of compromised community or enterprise releases
* Ongoing investigation and validation activities
* Recommended precautions for customers and users

## Recommended Precautions

* Review activity logs for suspicious activity
* Pin Terraform dependencies using HashiCorp dependency lock files
* Use official distribution channels for Terraform providers
* Temporarily avoid automated upgrades of Terraform, providers, and other HashiCorp software

## Indicators of Compromise

* IP addresses: 154.192.25[.]245, 32.197.127[.]15, 84.75.40[.]249, euploading[.]com, app.lhr[.]life

## Ongoing Investigation

* HashiCorp is continuing to investigate the incident and implement protective measures
* Will provide further updates as more information becomes available

## Related Topics

* HCSEC-2021-12 - Codecov Security Event and HashiCorp GPG Key Exposure
* HCSEC-2023-01 - HashiCorp Response to CircleCI Security Alert
* Terraform Updates for HCSEC-2021-12

## Activities

* HashiCorp is implementing restrictions on new software releases
* Customers and users are advised to take precautions to prevent unauthorized activity
* Further updates will be provided as more information becomes available