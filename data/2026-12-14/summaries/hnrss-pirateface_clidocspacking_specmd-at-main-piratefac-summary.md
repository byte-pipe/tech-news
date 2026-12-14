---
title: pirateface_cli/docs/PACKING_SPEC.md at main · pirateface/pirateface_cli · GitHub
url: https://github.com/pirateface/pirateface_cli/blob/main/docs/PACKING_SPEC.md
date: 2026-12-13
site: hnrss
model: gemma3:12b
summarized_at: 2026-12-14T15:42:45.564835
---

# pirateface_cli/docs/PACKING_SPEC.md at main · pirateface/pirateface_cli · GitHub

## Packing Standard for PirateFace CLI

This document outlines the packing standard for the pirateface_cli tool, ensuring consistent torrent creation regardless of the tool used.  It aims to resolve inconsistencies that arise from differing implementations, which lead to fragmented swarms and reduced seeding efficiency.  Installation is recommended via `uv tool install pirateface` and initial seeding with `pirateface seed --budget 10GiB`.

### Overview

The standard dictates specific choices within the torrent creation process, including layout, file order, piece size, padding, and hashing, to produce identical torrents from the same model folder.  Conformance requires byte-identical output to the reference hybrid builder (`seed/hybrid.py@e1c7dcc`).

### Key Areas of Standardization

*   **Layout:** Always a multi-file hybrid torrent (v1 + v2), even for single files.
*   **File Order:** Paths are sorted lexicographically by raw UTF-8 bytes, component by component.
*   **Piece Size:** Calculated based on the total size of the model, ranging from 256 KiB to 256 MiB.
*   **Padding:**  BEP 47 zero padding is applied to ensure files end on piece edges when multiple files are present.
*   **v2 Hashes:**  Each non-empty file is hashed using BEP 52 Merkle trees, built from 16 KiB blocks.
*   **infodictionary:** Contains exactly six keys, hashed using SHA-1 (v1) and SHA-256 (v2).

### Infohashes and Bencoding

*   **Canonical Bencoding:** Defines the format for integers, byte strings, lists, and dictionaries, emphasizing lexicographical sorting of keys.
*   **Six Info Keys:**  The `info` dictionary must contain six specific keys in a defined order: `file tree`, `files`, `meta version`, `name`, `piece length`, and `pieces`.
*   **Infohash Calculation:**
    *   v1 (btih): SHA-1 hash of the bencoded `info` dictionary.
    *   v2 (btmh): SHA-256 hash of the bencoded `info` dictionary.
    *   Fields outside of `info` (announce, etc.) do not affect the infohash.

### Root Name and Layout

*   **Root Name:** The `name` key in the `info` dictionary is the folder or repository basename (e.g., `author/model`).
*   **Multi-File Layout:** Hybrid torrents always use a multi-file layout, even with a single file.

### File Selection and Sorting

*   **File Selection:**  Varies based on the packing flow:
    *   Staged: Excludes files matching specific patterns (e.g., `.pycache__`, `id_rsa`, dotfiles).
    *   Unstaged: Includes all files except a top-level `.pad` directory.
    *   Work Lease: Packs the exact file list from the site lease.
*   **Path Rules:** Paths are relative, POSIX-compliant, and split into UTF-8 components. Empty directories are omitted, and symlinks are dereferenced.
*   **Sort Order:** Sorts paths lexicographically based on the bytewise UTF-8 representation of each component.

### Piece Length Calculation

The piece length is determined by the total size of the model, using a defined algorithm with minimum and maximum limits.  The piece length influences padding and v1 piece starting points.

| Total Bytes (Inclusive) | Piece Length | Binary Max |
|---|---|---|
| 0 .. 524,288,000 | 256 KiB (2^18) |  |
| 524,288,001 .. 1,048,576,000 | 512 KiB (2^19) |  |
| 1,048,576,001 .. 2,097,152,000 | 1 MiB (2^20) |  |
| 2,097,152,001 .. 4,194,304,000 | 2 MiB (2^21) |  |
| 4,194,304,001 .. 8,388,608,000 | 4 MiB (2^22) |  |
| 8,388,608,001 .. 16,777,216,000 | 8 MiB (2^23) |  |
| 16,777,216,001 .. 33,554,432,000 | 16 MiB (2^24) |  |
| 33,554,432,001 .. 67,108,864,000 | 32 MiB (2^25) |  |
| 67,108,864,001 .. 3,825,205,248,000 | 64 MiB (2^26) |  |
| 3,825,205,248,001 .. 7,650,410,496,000 | 128 MiB (2^27) |  |
| 7,650,410,496,001 .. unbounded | 256 MiB (2^28) |  |

### BEP 47 Padding and BEP 52 Merkle Trees

*   **Padding:** When multiple files are present, BEP 47 padding ensures files end on piece boundaries.
*   **v2 Merkle Trees:**  Each file is hashed using BEP 52 Merkle trees, creating a root hash for each file. The specific conventions for pad file paths and Merkle tree construction must be followed to reproduce existing infohashes.