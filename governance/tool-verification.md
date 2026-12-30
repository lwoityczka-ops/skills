# Third-party verification and approval

Record candidate, official source, exact revision/release and date, license and commercial restrictions, source and dependency review, known advisories, runtime/OS/architecture/RAM/disk compatibility, requested permissions, network destinations/telemetry, data handled, cost/quotas, alternatives/duplicates, integrity checks, isolation and rollback. Use independent source verification when origin is unclear. A checksum from the same untrusted source is not a trust anchor. Record unknowns as NOT TESTED.

Statuses: discovered; identity verified; review pending; recommended for approval; approved for specific version/environment; installed and verified; disabled/rejected. Never confuse these statuses. No third-party executable code, hooks, MCP servers, accounts or model downloads before the applicable approval. Use official pinned releases verified for provenance, not mutable latest or pipe-to-shell. Use a temporary isolated test with synthetic inputs and no secrets; inspect network behavior before connecting accounts. Reverify on upgrade, vulnerability reports or license changes. Reuse toolbox entries instead of adding duplicates.

For maintained text-only skills, use a selected, conflict-safe install and compare file hashes; do not overwrite local customization. Never install all folders indiscriminately.
