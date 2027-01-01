---
name: archicad-multiconn
description: Plan and independently verify scoped multi-project Archicad and IFC readiness automation without enabling native model access.
---

# Archicad multi-instance automation

## Start with governance

Use Spec Kit and the owner-approved [AI Learning Loop V1.0](https://github.com/lwoityczka-ops/skills/blob/5271027bc3f7a99b0a3cfc90873ff7f1cf9af0a1/ai-learning-loop/CONSTITUTION.md). R0 additional expenditure, isolated branches, synthetic models first, no installation or live desktop access without separate approval, no automatic merge. Use the existing OpenBIM exchange and Archicad/Revit interoperability skills for source hashes, units, coordinates, IFC geometry and professional review; this skill routes automation, not BIM certification.

## Canonical implementation

Use the [OmniBridge scoped synthetic batch candidate](https://github.com/lwoityczka-ops/omnibridge-mcp/commit/ebebd21ac97abde2ed42d90e257c49de2cfaf296). Do not introduce a second active MCP server. Its five-tool interface is contained; only explicitly granted fictional fixtures can be queried. The batch operation requires exactly two distinct known project/revision pairs, rejects the whole batch before computation if either is invalid, and returns each project's own summary, counts and illustrative readiness instead of merging quantities. No live adapter, script, port probing, file write or screenshot is authorized.

1. Verify exact candidate commit and evidence before any testing, and use its documented synthetic startup grants and structured `cad_read` operation. Do not invoke privileged terminal commands.
2. Verify a successful two-project query, reversed target order, one ungranted or stale target, invalid/extra fields, duplicate targets and clean session reset. Audit must not include caller scripts or project identifiers supplied by an unauthorized client.
3. Record observed operations, synthetic status, tests and reviewer separately. Readiness flags are incomplete-data indicators, not IFC geometry/schema compliance or native multi-instance proof.

## Candidate sources and duplication decision

Read-only metadata reviewed 2027-01-01. Revalidate these exact commits, not a mutable latest version, before proposing installation:

| Source | Observed metadata | Decision |
| --- | --- | --- |
| [multiconn_archicad](https://github.com/SzamosiMate/multiconn_archicad/tree/c5e57ca7e382254f31f0c9e2b7b8acd8b87240b3) | MIT; pyproject 0.12.0; Python 3.12 to below 3.16; archicad binding at least 30.3000 | Candidate library only, not installed; review older host compatibility and transitive dependencies before use. |
| [tapir-archicad-MCP](https://github.com/SzamosiMate/tapir-archicad-MCP/tree/abcc559a557cd1a05d28ce8cbe82d429d19f65c2) | MIT; pyproject 1.0.2; MCP 2.x and multiconn 0.12.0 | Overlapping discovery, command execution and file/model mutation capabilities; do not connect as an additional autonomous server. |
| [Tapir add-on](https://github.com/ENZYME-APD/tapir-archicad-automation/tree/aaffb4ee1cde19c92e3e7c6cf1279b8ceb50bf39) | MIT repository metadata; native SDK/product rights separate | Candidate add-on; no plugin installation or native command execution. |
| [Graphisoft JSON API](https://archicadapi.graphisoft.com/JSONInterfaceDocumentation/) | Local HTTP API and SI units documented for the observed version | Prefer official supported read commands where sufficient; localhost is not authentication. |
| [ECC DevKit watch](https://github.com/lwoityczka-ops/ECC/commit/8d676841d8f344e6d352f548e18edc9a955cecd5) | Offline metadata comparison, workflow disabled | Version notices are review inputs, not permission to fetch or install SDK material. |

Review origin, dependency graph, license and native product rights, advisory/telemetry and file/network permissions, hashes and rollback. Optional dialog automation, arbitrary command forwarding, mutation, exports, Teamwork and third-party accounts remain excluded. No scanning open project processes or connecting to ports until an owner-authorized desktop acceptance plan exists.

## Future native acceptance (NOT TESTED)

Require separately authorized licensed Archicad installation and fictional copies. The operator must identify exactly two specific projects, verify independently bound process identity and model revision (ports or displayed names alone are inadequate), explicitly grant scoped read operations, then verify each independently measured reference result. Reject disconnected/replaced sessions, stale responses, unauthorized project access, oversized or unexpected responses, and restore no native state automatically. Stop when identity is uncertain. No real model edits or data uploads. Record the host version, add-on build, license/permissions, local data and cost boundaries, independent verification, recovery and explicit release decision. Native compatibility, all third-party installations, and actual IFC exchange are NOT TESTED in the synthetic candidate.
