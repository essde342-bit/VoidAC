# VoidAC — AntiCheat 4.0.0

Paper 1.21.4 anti-cheat plugin targeting Java 21.

The full source project is stored in `AntiCheat-4.0.0-Sources.zip`. GitHub Actions extracts it, runs `mvn --batch-mode --no-transfer-progress clean verify`, and publishes `AntiCheat-4.0.0.jar` as a workflow artifact.

Build status and limitations are documented in the source archive's `BUILD_STATUS.md` and `REVIEW-AND-ROADMAP.md`.

Automatic punishments and setback are disabled by default. Test on a staging server before enabling enforcement.
