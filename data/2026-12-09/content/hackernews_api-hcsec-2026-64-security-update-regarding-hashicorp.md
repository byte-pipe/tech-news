---
title: HCSEC-2026-64 - Security Update Regarding HashiCorp CI Systems - Security - HashiCorp Discuss
url: https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844
site_name: hackernews_api
content_file: hackernews_api-hcsec-2026-64-security-update-regarding-hashicorp
fetched_at: '2026-12-09T06:00:23.373496'
original_url: https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844
author: Arqu
date: '2026-12-08'
published_date: '2026-12-07T18:51:49+00:00'
description: 'Bulletin ID: HCSEC-2026-64 Publication Date: December 7, 2026 On December 5, 2026, HashiCorp identified potentially malicious activity involving our continuous integration (CI) systems. We initiated an investigation an…'
tags:
- hackernews
- trending
---

# HCSEC-2026-64 - Security Update Regarding HashiCorp CI Systems

Security

james.warren

 December 7, 2026, 6:51pm
 

1

Bulletin ID:HCSEC-2026-64Publication Date:December 7, 2026

On December 5, 2026, HashiCorp identified potentially malicious activity involving our continuous integration (CI) systems. We initiated an investigation and took steps to contain the activity. Our investigation includes assessing potential unauthorized access to credentials used in our software build, signing, and distribution processes, as well as any potential impact on published software releases.

We are continuing to investigate the scope of unauthorized activity, identify and rotate affected credentials, and assess potential impacts on our products and software distribution processes.

Based on our investigation to date, we have not identified evidence that published community or enterprise releases of HashiCorp products have been compromised.Our investigation and validation activities remain ongoing, and we will update this assessment as additional information becomes available.

As a precaution, we are implementing restrictions on new software releases while we continue our investigation and complete appropriate security validation and credential remediation activities.

Recommended Precautions

While our investigation continues, we recommend that customers and users take the following precautions:

* Review activity logsfor suspicious or unauthorized activity, including activity associated with the indicators of compromise listed below.
* Pin Terraform dependenciesusing HashiCorp dependency lock files to help prevent unintended changes to provider versions. Additional guidance is available in theTerraform Dependency Lock File documentation.
* Use official distribution channelswhen obtaining Terraform providers, including theTerraform Registry.
* Temporarily avoid automated upgradesof Terraform, providers, and other HashiCorp software while we complete our investigation and rotate potentially affected signing credentials.

Indicators of Compromise

The following indicators have been identified in connection with the investigation:

* 154.192.25[.]245
* 32.197.127[.]15
* 84.75.40[.]249
* euploading[.]com
* app.lhr[.]life

Ongoing Investigation

We recognize the importance of the security and integrity of HashiCorp products and the trust our customers and community place in us.

We are continuing to investigate this incident, implement appropriate protective measures, and assess potential impacts. We will provide further updates as more information becomes available.

### Related topics

Topic

Replies

Views

Activity

HCSEC-2021-12 - Codecov Security Event and HashiCorp GPG Key Exposure

Security

security-nomad

 , 
 
security-consul

 , 
 
security-vault

 , 
 
security-terraform

2

68031

 May 4, 2021
 

HCSEC-2023-01 - HashiCorp Response to CircleCI Security Alert

Security

3

14652

 April 24, 2023
 

Terraform Updates for HCSEC-2021-12

Terraform

0

26276

 April 24, 2021
 

Impact of GPG Key Exposure (HCSEC-2021-12) on Terraform Cloud, Terraform Enterprise, & plugin use

HCP Terraform

2

2461

 April 27, 2021
 

HCSEC-2024-04 - Terraform Registry Module Supply Chain Security Improvements

Security

security-terraform

0

5336

 February 15, 2024