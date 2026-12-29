# Archiving and restoring simulations

Simulation data on scratch storage may be temporary or difficult to share. This guide covers archive contents, packaging and restore verification for analysis and solver restarts.

## Decide what to keep

- **For analysis**, keep the underlying measurements, units, plotting scripts and a reference figure.
- **For a restart**, keep a complete checkpoint, mesh, input deck, solver build and restart command. Record any required partition count.
- **For both**, include a README with the run ID, code revision, environment, expected results and the commands to reproduce them.

Stage a self-contained directory. Replace links to scratch files with copies of the required data. Stop writers before creating checksums.

## Choose a container for the files

| Format | Use case | Limitations |
| --- | --- | --- |
| Uncompressed `.tar` | Bundling many files, especially compressed arrays or images | Saves directory entries but uses roughly the original space |
| `.tar.zst` | Large collections of logs, text decks and compressible fields | Requires [Zstandard](https://github.com/meta/zstd) on the recovery host |
| `.tar.gz` | Sharing with Linux systems where gzip is already installed | Compression can be slow for large campaigns |
| [BagIt](https://www.rfc-editor.org/info/rfc8493/) | A repository or collaborator wants a standard directory structure and manifests | Adds packaging conventions and needs separate compression if required |

For a multi-terabyte campaign, group files by the unit you expect to restore, such as a case or a checkpoint interval. Retrieving one case from a single compressed campaign archive can require reading most of it.

??? example "Package one case"

    Run from the directory containing `case-0042/`. The commands use [GNU find](https://manpages.debian.org/trixie/findutils/find.1.en.html), [sha256sum](https://manpages.debian.org/trixie/coreutils/sha256sum.1.en.html) and [GNU tar](https://manpages.debian.org/trixie/tar/tar.1.en.html) with Zstandard. Use a new archive name for each revision.

    ```bash
    set -euo pipefail
    (
      cd case-0042
      find . -type f ! -path './SHA256SUMS' -print0 |
        LC_ALL=C sort -z |
        xargs -0 -r sha256sum > SHA256SUMS
    )
    tar --zstd -cf case-0042.tar.zst case-0042
    sha256sum case-0042.tar.zst > case-0042.tar.zst.sha256
    ```

The outer checksum detects archive damage; the inner manifest identifies changed files. Store the archive and checksum together, with an independent copy in another failure domain. Record a trusted checksum in the campaign record.

??? example "Restore into a fresh directory"

    Run from the directory containing the archive and checksum. The first command verifies the archive checksum; the last verifies restored files.

    ```bash
    set -euo pipefail
    sha256sum --check case-0042.tar.zst.sha256
    restore_dir=$(mktemp -d ./restore-0042.XXXXXXXX)
    tar --zstd -xf case-0042.tar.zst -C "$restore_dir"
    (
      cd "$restore_dir/case-0042"
      sha256sum --check SHA256SUMS
    )
    ```

If a checksum fails, recover from the independent copy. After verification, regenerate a figure or advance the checkpoint in a separate output directory. Record the date, software versions and result; this can reveal missing dependencies that checksums cannot detect.
