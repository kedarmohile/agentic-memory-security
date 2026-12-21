# Alpha release checklist

- Review and resolve outstanding pull requests; do not claim unmerged features.
- Verify regression tests, wheel installation and container smoke test.
- Verify package name availability and configure PyPI trusted publishing separately.
- For validation only, leave the `publish` input off when manually running **Package validation and publication**. The validation job still runs regression tests and wheel/container smoke checks, and uploads the distributions as a workflow artifact.
- After the packaging change is merged and registry publication is approved, run the workflow on `main` with `publish` enabled to publish the container to GHCR. This does not publish a Python package to PyPI.
- Verify GHCR visibility and digest before announcing.
- Create version tag and GitHub release v0.1.0-alpha.1 with scope and known limitations.
- Create public GitHub Project board and enable Discussions in repository settings.

Alpha is synthetic only. No commercial system has been validated. AI-assisted development; contributor credit follows actual contributions.
