# Worked examples

All identifiers and observations below are fictional.

## Merged source never reached a build

**Request:** Diagnose why a merged homepage fix is absent. Provider reads are authorized; publication is not requested.

**Evidence:** Main points to source B. The canonical build-info response and active version point to A. A complete bounded build history contains a successful A build and no B build. The connection watches the expected main branch with matching path rules; no build is active.

**Conclusion:** The observed gap is trigger-to-build, not a compilation failure or proof of stale browser cache. Report the missing build and relevant integration evidence. Propose starting B through the existing production pipeline if the owner authorizes recovery. Do not upload a locally rebuilt Worker or claim that the source is live.

**After an authorized recovery:** Record the exact new build, its source B, successful publication, active version traffic, and canonical behavior. A missing response from the start operation requires a state read before another start.

## New upload, old traffic

**Request:** Explain why users intermittently see an old price label after a successful release.

**Evidence:** Version B exists, but the active deployment sends 80% to A and 20% to B. The inspected preview always serves B. The expected label appears only on B. There is no permission to change traffic.

**Conclusion:** The preview and upload are valid evidence for B, but not for complete rollout. Record both active versions and their source mappings. Report the current traffic split and the intended rollout question; do not call the release fully available or automatically promote B.

## Fresh HTML imports an old asset

**Request:** Diagnose an absent dialog fix. Canonical HTML is current and has `no-store`; its module reference still names the old asset version.

**Evidence:** The release built source B, but a generated template was not regenerated before the asset manifest was packaged. The requested old module matches what the HTML references. No stale edge response has been demonstrated.

**Repair direction:** Correct the maintained generator or build ordering and rebuild through the owning pipeline. Verify the new HTML-to-module reference and the actual dialog flow separately. A broad cache purge cannot make an old manifest reference the new module.
