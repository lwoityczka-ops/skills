---
name: revit-dynamo
description: Route version-aware Revit and Dynamo build preparation, local tests, and signed-artifact review through the canonical ArchiStudio candidate.
---

# Revit and Dynamo multi-version builds

## Governance first

Use Spec Kit, [AI Learning Loop V1.0](https://github.com/lwoityczka-ops/skills/blob/5271027bc3f7a99b0a3cfc90873ff7f1cf9af0a1/ai-learning-loop/CONSTITUTION.md), and ArchiStudio's existing BIM exchange / production quality skill belt. R0 additional expenditure; isolate branches, original source and synthetic fixtures. No installation, package restore, desktop access, cloud workflow activation or signing without separate approval. No automatic merge. Independent verification is required before candidate release decisions.

## One canonical build contract

Use [ArchiStudio Revit/Dynamo build contract](https://github.com/lwoityczka-ops/archi-studio/commit/3a9b421d5ade830b9e73756ad949a6fbf1995501). It contains a single Dynamo probe project for all supported years, separate read-only Revit compilation probe with explicit local DLL references, proposed xUnit test source and a dormant workflow. Keep native source in ArchiStudio rather than duplicating it in this skill.

| Revit year | Proposed target framework | Host validation |
| --- | --- | --- |
| 2025 | net8.0-windows | NOT TESTED |
| 2026 | net8.0-windows | NOT TESTED |
| 2027 | net10.0-windows | NOT TESTED |

Autodesk [2026 development requirements](https://help.autodesk.com/cloudhelp/2026/ENU/Revit-API/files/Revit_API_Developers_Guide/Introduction/Getting_Started/Welcome_to_the_Revit_Platform_API/Revit_API_Revit_API_Developers_Guide_Introduction_Getting_Started_Welcome_to_the_Revit_Platform_API_Development_Requirements_html.html) document .NET 8. The [2027 migration note](https://help.autodesk.com/cloudhelp/2027/ENU/Revit-WhatsNew/files/GUID-8D7A4715-EAF8-4BD1-BE78-061F900D0BCE.htm) specifies .NET 10 and SDK 10.0.100; conflicting legacy requirements guidance must be reconciled against exact installed patch by an authorized developer. Check exact [Dynamo compatibility](https://help.autodesk.com/view/RVT/2026/ENU/?caas=caas%2Fsfdcarticles%2Fsfdcarticles%2FWhich-Dynamo-versions-are-supported-for-Revit.html) per host build. DynamoRevit repository licence metadata is Apache-2.0, not a grant to redistribute proprietary Revit API DLLs or licensed product components. No vendor files have been copied.

Dynamo 4.2.1 [documents built-in DynamoMCP](https://help.autodesk.com/cloudhelp/2027/ENU/RevitDynamo/files/Whats_New_in_Dynamo_for_Revit/Release_Notes_Archive/RevitDynamo_Whats_New_in_Dynamo_for_Revit_Release_Notes_Archive_Release_Notes_for_Dynamo_for_Revit_4_2_1_html.html). Do not duplicate it, activate it or expose graph editing to an autonomous agent. First review its exact version, local permissions, data flow, costs and overlaps with canonical OmniBridge.

## Verification sequence

1. Inspect the pinned build contract and its evidence; run the standard-library static checks only in the approved environment. Static source checks are not MSBuild or xUnit execution.
2. After separate owner approval, require reviewed and licensed local Windows/.NET and Revit assemblies matching exact years and patch versions. Review transitive dependency licences and security, hashes and offline package feed. Do not restore the proposed pins until the exact packages, locks and cost are approved.
3. Compile each year in isolation; run xUnit, verify output/lock separation, actual target framework and assembly identity. Check all generated files for vendor DLLs, secrets and unrelated data. No automatic registration.
4. With distinct approval for desktop work, use fictional models and graphs to verify read-only command registration and Dynamo import; retain exact application and plug-in build, input fixtures and results. Verify negative permissions and rollback independently.
5. Select an approved signing strategy and R0 execution route; Authenticode, strong-name and attestations are distinct. Record artifact hash, verified signer identity, signature status and provenance. Never commit credentials or release without approval.

CalVer candidate 2027.1.0 is a source version proposal, not a released package. Workflow remains manually dispatched with a false job condition and no artifact publishing/signing; no hosted runner is approved. Actual .NET compile, xUnit run, package restore, signing, native Revit/Dynamo verification, and cloud builds are NOT TESTED. Record PASS, FAIL, NOT TESTED or N/A with owner, independent evidence and next action. No native compatibility or production readiness claim until all critical gates pass.
