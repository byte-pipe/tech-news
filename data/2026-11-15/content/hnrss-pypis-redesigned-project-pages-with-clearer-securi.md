---
title: PyPI's redesigned project pages with clearer security signals are now live - The Python Package Index Blog
url: https://blog.pypi.org/posts/2026-11-06-ui-updates-complete/
site_name: hnrss
content_file: hnrss-pypis-redesigned-project-pages-with-clearer-securi
fetched_at: '2026-11-15T22:28:28.789018'
original_url: https://blog.pypi.org/posts/2026-11-06-ui-updates-complete/
date: '2026-11-14'
description: PyPI now makes it simple to check where release files come from, with a dedicated security tab, a rebuilt release files tab, and refreshed documentation.
tags:
- hackernews
- hnrss
---

# PyPI's redesigned project pages with clearer security signals are now live

In July, weannounced a series of planned updatesto the PyPI user interface. Shaped byuser research with members of the Python community, the updates aim to improve how we surface security signals and display package details.

We're pleased to share that this work is now complete and live onPyPI.

## Context¶

With the rapid growth of the Python ecosystem, PyPI has become an increasingly attractive target for malicious actors. In response, the PyPI team hasdelivered many security featureswhile taking a more active role in helping PyPI users assess and understand package security.

Digital attestations, introduced in 2024, are an example of this effort, providing a verifiable record of a release file'sprovenance(where it came from). However, provenance and attestations are still unfamiliar concepts for many PyPI users, and PyPI's interface did little to communicate their meaning, importance, or limitations.

To address this, PyPI partnered withKabu Creativeto bring clearer security signals to the PyPI UI, implementing the recommendations developed in theOpenSSF Attestations Style Guide.

Here's a look at what's changed, what it means for you, and what actions you can take.

## The New Security Tab¶

The newsecurity tabcommunicates release provenance states and displays per-file attestations, giving you a dedicated place to verify where the release files came from.

The new security tab on a PyPI project detail page

### Provenance States¶

PyPI calculates each release's provenance state by checking whether each release file has an attestation. Typically, a release will be in one of two states:

#### Full Provenance¶

This means that 100% of the release files have attestations, carrying either or both of the supported attestation types:

PyPI Publishattestationsconfirm the file was published by aPyPI Trusted Publisher:

A 
PyPI Publish attestation
 on PyPI

SLSA Build Provenanceattestationslink the file back to its exact source commit, build platform, and instructions:

A 
SLSA Build Provenance attestation
 on PyPI

You can review attestation metadata directly in the UI, or click on the transparency log link for more information.

#### No Provenance¶

"No provenance" simply means that no file in the release has an attestation. This is typical for older releases or projects that have not yet configured Trusted Publishing.No provenance does not necessarily indicate that a release or release file is malicious; it instead means that thefile origin cannot be cryptographically verified.

When there is no provenance, you should rely on surrounding trust signals to assess security, such as maintainer history, release patterns, and repository activity. If you maintain the package, consider usingTrusted Publishingwith apublisher that generates attestationsfor your next release.

### Provenance Warnings¶

Provenance warnings are designed to help you identify when a file may not have come from the project's maintainers, for example, if an attacker has taken over an account or a publishing workflow.

When provenance metadata looks unusual or conflicts with a project's history, PyPI surfaces a prominent warning. Many warnings have legitimate explanations, but each one is worth checking before you install.

#### Incomplete Provenance¶

This means that some files carry attestations while others do not (e.g., wheels were published via Trusted Publishing, but the source tarball was uploaded using an API token).

Exercise caution if you see this warning. Check release notes for build issues or ask in the project's issue tracker before installing.

#### Inconsistent Provenance¶

This warning indicates that files within the same release originate from different build systems or source repositories.

Check the attestation metadata to confirm whether all files came from sources controlled by the maintainers.

#### Change of Provenance¶

This warning tells you that the release files originated from a different repository or workflow than a previous release. While often legitimate (such as an organization name change or repository migration), it can also indicate a compromised pipeline or account takeover.

If you see this warning, check the project release notes or official channels to confirm that an infrastructure migration was planned.

#### Loss of Provenance¶

This means that a project that previously published with attestations has changed to uploading release files without them.

Check whether the maintainers intentionally changed their publishing process, for example by switching back to API tokens, or by changing their publishing configuration so that it no longer generates attestations. If this is unexpected, treat the release with skepticism until verified.

To learn more about provenance and attestations, including provenance warnings, see ouruser documentation.

An example provenance warning on PyPI, showing a release with 
incomplete provenance

## Redesigned Project Detail Page¶

To support these changes, the project detail page has also been updated:

* Provenance warnings now appear at the top of the page, alongside status banners for yanked releases, archived projects, and pre-releases. If a project or release isquarantined, only the quarantine banner is shown, as it takes precedence over all other warnings and banners.
* When a release has full provenance or provenance warnings, its provenance state is displayed in the sidebar, linking through to the security tab for more information.
* Metadata is now ordered by utility and labeled as "PyPI data" or "Data verified by PyPI", replacing the old design where data was grouped and ordered by verification status.

The redesigned metadata sidebar, with information ordered by utility

## Release Files and Release History¶

The redesignedrelease files tabhelps you find the right file by searching and filtering long lists. You can also view the provenance state of each file within the table, and quickly identify late files, which are marked with an orange warning icon.

Late file warnings are shown when one or more files were uploaded more than 14 days after the initial release timestamp. These warnings only appear on releases prior to July 2026, when a policy was introduced toreject new files after 14 days.

Therelease history tabnow also provides more details about each release, exposing file count, provenance state, and release status (i.e., quarantined, yanked, archived, or pre-release).

The redesigned release history tab, with release status, file count, and provenance state

## Getting Help¶

Alongside the interface updates,PyPI's user documentationhas been extended to help you better navigate package security. Read ourpackage security guideto learn about:

* Assessing source code security
* Checking provenance (where a package came from)
* Verifying package integrity
* Protecting yourself from common security attacks
* Reporting security issues

## Looking Ahead & Acknowledgments¶

The new security tab gives PyPI a dedicated home for future attestation types and security notices. To help the wider open source ecosystem benefit from this work, we've alsopublished a case study in the OpenSSF Attestations Style Guidedetailing the design patterns and warnings developed during this project.

This initiative was funded by theOpen Source Security Foundationand implemented byKabu Creative. We would like to thankDustin Ingram,Zach Steindler, and the members of theOpenSSF Securing Software Repositories Working Groupfor championing this effort. Special thanks toMike Fiedler,Jacob Coffee, and members of the PyPI team for their thoughtful design feedback and code reviews,@cofiemfor their contributions to the new release files tab, and ouruser interview participantsand community testers for helping shape the final design.

Finally, we would like to thank the OpenSSF for its funding and continued partnership in securing the Python packaging ecosystem.

 Back to top