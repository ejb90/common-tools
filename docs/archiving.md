# Archiving and restoring simulations

Archive enough to answer two questions later. Can a colleague regenerate the published figure? Can they restart the solver at the checkpoint you used?

## Decide what to keep

- **For analysis**, keep the underlying measurements, units, plotting scripts and a reference figure.
- **For a restart**, keep a complete checkpoint, mesh, input deck, solver build and restart command. Record any required partition count.
- **For both**, include a README with the run ID, code revision, environment, expected results and the commands to reproduce them.

Stage a self-contained directory. Replace links to scratch files with copies of the required data. Stop writers before creating checksums.

## Choose a container for the files

| Format | Good fit | Cost |
| --- | --- | --- |
| Uncompressed `.tar` | Bundling many files, especially compressed arrays or images | Saves directory entries but uses roughly the original space |
| `.tar.zst` | Large collections of logs, text decks and compressible fields | Requires [Zstandard](https://github.com/meta/zstd) on the recovery host |
| `.tar.gz` | Sharing with Linux systems where gzip is already installed | Compression can be slow for large campaigns |
| [BagIt](https://www.rfc-editor.org/info/rfc8493/) | A repository or collaborator wants a standard directory structure and manifests | Adds packaging conventions and needs separate compression if required |

For a multi-terabyte campaign, group files by the unit you expect to restore, such as a case or a checkpoint interval. Retrieving one case from a single compressed campaign archive can require reading most of it.

## Package one case

Run these Bash commands from the directory containing `case-0042/`. They use [GNU find](https://manpages.debian.org/trixie/findutils/find.1.en.html), [sha256sum](https://manpages.debian.org/trixie/coreutils/sha256sum.1.en.html) and [GNU tar](https://manpages.debian.org/trixie/tar/tar.1.en.html) with Zstandard. Choose a fresh archive name for each revision.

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

The outer checksum detects damage during storage or transfer. The inner manifest identifies which restored files differ. Keep the archive and checksum together on managed storage, plus an independent copy in another failure domain. Keep a trusted copy of the checksum in the campaign record.

## Restore into a fresh directory

Retrieve both files from storage. Start in the directory containing the downloaded archive and its checksum.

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

If a checksum fails, recover from the other copy before proceeding. Once the files match, regenerate one figure or advance the checkpoint by a few steps in a separate output directory. Record the date, software versions and outcome. This last step exposes missing dependencies that checksums cannot detect.
