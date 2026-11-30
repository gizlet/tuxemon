# Tuxemon for Gizlet

This repository packages Tuxemon for the R36S.
Keep upstream game code and assets at the revision pinned in `scripts/dev.sh`.
Put handheld integration in `app/`.

Use `scripts/dev.sh run`, `scripts/dev.sh build`, `scripts/dev.sh test`, and
`scripts/dev.sh package`. The GitHub Actions workflow runs the pinned
`gizlet/skill` checker. See `README.md` for prerequisites,
controls, and the physical-device checks.
