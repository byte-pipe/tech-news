---
title: 'GitHub - bitcoin/bitcoin: Bitcoin Core integration/staging tree · GitHub'
url: https://github.com/bitcoin/bitcoin
site_name: github
content_file: github-github-bitcoinbitcoin-bitcoin-core-integrationstag
fetched_at: '2026-12-06T00:07:54.513902'
original_url: https://github.com/bitcoin/bitcoin
author: bitcoin
description: Bitcoin Core integration/staging tree. Contribute to bitcoin/bitcoin development by creating an account on GitHub.
---

master
Branches
Tags
Go to file
Code
Open more actions menu

## Latest commit

 

## History

51,858 Commits
51,858 Commits

## Folders and files

Name
Name
Last commit message
Last commit date
.github
.github
 
 
.tx
.tx
 
 
ci
ci
 
 
cmake
cmake
 
 
contrib
contrib
 
 
depends
depends
 
 
doc
doc
 
 
share
share
 
 
src
src
 
 
test
test
 
 
.editorconfig
.editorconfig
 
 
.gitattributes
.gitattributes
 
 
.gitignore
.gitignore
 
 
.python-version
.python-version
 
 
.style.yapf
.style.yapf
 
 
CMakeLists.txt
CMakeLists.txt
 
 
CMakePresets.json
CMakePresets.json
 
 
CONTRIBUTING.md
CONTRIBUTING.md
 
 
COPYING
COPYING
 
 
CTestConfig.cmake
CTestConfig.cmake
 
 
INSTALL.md
INSTALL.md
 
 
README.md
README.md
 
 
SECURITY.md
SECURITY.md
 
 
libbitcoinkernel.pc.in
libbitcoinkernel.pc.in
 
 
ruff.toml
ruff.toml
 
 
vcpkg.json
vcpkg.json
 
 
View all files

## Repository files navigation

# Bitcoin Core integration/staging tree

https://bitcoincore.org

For an immediately usable, binary version of the Bitcoin Core software, seehttps://bitcoincore.org/en/download/.

## What is Bitcoin Core?

Bitcoin Core connects to the Bitcoin peer-to-peer network to download and fully
validate blocks and transactions. It also includes a wallet and graphical user
interface, which can be optionally built.

Further information about Bitcoin Core is available in thedoc folder.

## License

Bitcoin Core is released under the terms of the MIT license. SeeCOPYINGfor more
information or seehttps://opensource.org/license/MIT.

## Development Process

Themasterbranch is regularly built (seedoc/build-*.mdfor instructions) and tested, but it is not guaranteed to be
completely stable.Tagsare created
regularly from release branches to indicate new official, stable release versions of Bitcoin Core.

Thehttps://github.com/bitcoin-core/guirepository is used exclusively for the
development of the GUI. Its master branch is identical in all monotree
repositories. Release branches and tags do not exist, so please do not fork
that repository unless it is for development reasons.

The contribution workflow is described inCONTRIBUTING.mdand useful hints for developers can be found indoc/developer-notes.md.

## Testing

Testing and code review is the bottleneck for development; we get more pull
requests than we can review and test on short notice. Please be patient and help out by testing
other people's pull requests, and remember this is a security-critical project where any mistake might cost people
lots of money.

### Automated Testing

Developers are strongly encouraged to writeunit testsfor new code, and to
submit new unit tests for old code. Unit tests can be compiled and run
(assuming they weren't disabled during the generation of the build system) with:ctest. Further details on running
and extending unit tests can be found in/src/test/README.md.

There are alsoregression and integration tests, written
in Python.
These tests can be run (if thetest dependenciesare installed) with:build/test/functional/test_runner.py(assumingbuildis your build directory).

The CI (Continuous Integration) systems make sure that every pull request is tested on Windows, Linux, and macOS.
The CI must pass on all commits before merge to avoid unrelated CI failures on new pull requests.

### Manual Quality Assurance (QA) Testing

Changes should be tested by somebody other than the developer who wrote the
code. This is especially important for large or high-risk changes. It is useful
to add a test plan to the pull request description if testing the changes is
not straightforward.

## Translations

Changes to translations as well as new translations can be submitted toBitcoin Core's Transifex page.

Translations are periodically pulled from Transifex and merged into the git repository. See thetranslation processfor details on how this works.

Important: We do not accept translation changes as GitHub pull requests because the next
pull from Transifex would automatically overwrite them again.