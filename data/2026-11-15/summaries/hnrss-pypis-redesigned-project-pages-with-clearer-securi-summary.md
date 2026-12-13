---
title: "PyPI's redesigned project pages with clearer security signals are now live - The Python Package Index Blog"
url: https://blog.pypi.org/posts/2026-11-06-ui-updates-complete/
date: 2026-11-14
site: hnrss
model: llama3.2:1b
summarized_at: 2026-11-15T22:42:34.219047
---

# PyPI's redesigned project pages with clearer security signals are now live - The Python Package Index Blog

# PyPI's redesigned project pages with clearer security signals are now live

## Key Updates to PyPI's Interface

* The PyPI user interface has undergone significant changes to improve how security signals are displayed and surfaced to users
* These updates aim to enhance user understanding of package security and provide more transparency into release provenance
* The redesigned interface includes features such as a new security tab and improved provenance state indicators

## What Changed and What it Means

* The new security tab provides a dedicated space for users to verify the provenance of release files
* The tab displays attestation metadata for each release file, including attestations from trusted publishers and build platforms
* The new tab also links to the transparency log for more information on attestation metadata
* A "no provenance" indicator is also available, which suggests that the file origin cannot be cryptographically verified

## Key Features and Recommendations

* The new security tab aims to improve user understanding of package security and provide more transparency into release provenance
* The tab is designed to work with the OpenSSF Attestations Style Guide and is based on the recommendations from Kabu Creativeto
* Users can review attestation metadata directly in the UI or click on the transparency log link for more information
* The new tab provides a dedicated space for users to verify the provenance of release files, reducing reliance on surrounding trust signals such as maintainer history and release patterns

## Takeaways and Next Steps

* The redesigned interface is now live and available for users to explore
* Users can review attestation metadata in the new security tab or click on the transparency log link for more information
* Users who maintain packages should consider using Trusted Publishing with a publisher that generates attestations for their next release to improve security
* Users can also explore the OpenSSF Attestations Style Guide for more information on attestation metadata and provenance state indicators