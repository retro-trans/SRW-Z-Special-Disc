# Publishing a Special Disc release

Release format follows retro-trans/retro-trans-tools `docs/RELEASE_STANDARD.md`. The initial v0.3.0 integration uses revision `a89935e9d0662266207f811fdf29844a56301144`.

For v0.3.20, packaging uses Retro Trans revision `f006279c029a9d543b775c3eaaa3e67752f92196` and provides clean-disc, v0.3.0 and v0.3.16 routes.

1. Keep original images and corpora under ignored `work/` locations. Run `python -B tools/export_public.py` for a dry run, inspect its sample, then use `--write` to refresh the English-only review exports. Also run `python -B tools/export_release_current.py --write` for the current installed battle, post-save and UI English. This step requires the private translation inputs and caches.
2. Stage only documentation, tools and English exports. Run `python -B tools/check_publication.py` to audit the actual Git index. Inspect the staged diff and commit it before packaging.
3. Obtain the pinned Retro Trans source separately. Run `python -B tools/prepare_release.py --retro-trans <checkout>` for a packaging dry run, then add `--write`. Source/target defaults are the local clean Special Disc image and v0.3.20 ISO; exact published v0.3.0 and v0.3.16 images are also required for upgrades. The output directory must not exist.
4. The helper uses the official builder to encode without a local-path application header, reconstruct and verify the entire target. It adds raw-image SHA-1 aliases for DVD CHD recognition, refreshes checksums and validates the final package. The manifest pins the committed repository revision.
5. Test the actual image with `Catalog`, `recognize` and `apply_plan` from the pinned Retro Trans version. Verify the resulting SHA-256 against the manifest. CHD recognition must resolve to the same source node (the local source CHD is a single MODE1/2048 data track, not a DVD-tagged container); direct application remains gated by the extracted SHA-256.
6. Push the source and immutable `v0.x.y` tag. Create a draft GitHub release with all files from the release output directory, using the matching `docs/releases/` notes. Verify uploaded sizes and SHA-256 digests before publishing. Do not upload the original image, patched ISO, private build receipt or private input archive.
7. Public app discovery requires a public repository and a published, non-draft, non-prerelease GitHub release. A numeric test build can be clearly described as untested in its title and notes. Do not change repository visibility without owner authorization. After publication, request a scoped catalog refresh in retro-trans/retro-trans-tools and check the resulting catalog route.

Canonical assets are exactly one `BUILD-MANIFEST.json`, all manifest-listed `.xdelta` patches, `VALIDATION.json`, and `SHA256SUMS.txt`. Keep SHA256SUMS.txt limited to the manifest, validation report and patches: the catalog importer downloads only those files before checking it. Versioned README/changelog assets are checked separately using GitHub upload digests. Never overwrite an existing published patch or move its tag; use a new version for changed game bytes. When adding an explicitly requested upgrade route to an unchanged target, preserve existing patch entries and hashes, then update the canonical manifest, validation report, checksums and patch-selection documentation together. `tools/add_upgrade_release.py` prepares this additive v0.3.0-to-v0.3.16 package in a new directory and validates it before upload.

The public translation files support review but intentionally omit original scripts and local build inventories. Historical documentation may name private intermediate files; those files are not included in the Git repository.

## v0.9.0

Use `tools/prepare_release_0_9_0.py --retro-trans <clean-current-checkout> --write` after auditing/committing publication source. This packages the pinned hardware-tested v0.3.54 bytes under the user-requested v0.9.0 version, with original and public-v0.3.20 routes. Use `tools/verify_release_0_9_0.py` for staged/live Automatic checks. See `docs/BUILD_0.9.0.md`; older instructions above describe their respective releases.

Run Automatic verification in an isolated Python 3.10+ environment with the selected Retro Trans checkout installed (including its pinned HTTPS dependencies from `pyproject.toml`). A bare older system Python can perform local patch checks but lacks the application's supported Windows HTTPS runtime. The v0.9.0 live check used an isolated Python 3.11 environment; no TLS checks were disabled.
