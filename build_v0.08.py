import os, shutil, subprocess, json, hashlib, re
# Requires: the V0.07 zip extracted at SRC; a git clone of ksarith/Astroid-miner at /tmp/am with the LazarusForgeV0 remote fetched as 'lf'.
SRC='/tmp/v07/Astroid-miner-AstroidMinerV0.07'
DST='/tmp/build/Astroid-miner-AstroidMinerV0.08'
shutil.rmtree('/tmp/build',ignore_errors=True); os.makedirs('/tmp/build')
shutil.copytree(SRC,DST)
def rd(p): return open(os.path.join(DST,p),encoding='utf-8',newline='').read()
def wr(p,s): open(os.path.join(DST,p),'w',encoding='utf-8',newline='').write(s)
def sub1(p,old,new):
    s=rd(p); assert s.count(old)==1,(p,old[:60],s.count(old)); wr(p,s.replace(old,new))
PEND="> **[PENDING FURTHER REVIEW]** Restored 2026-11-27 from the Astroid-miner repository at HEAD `3bf7865` per Ksarith Gate 5 ruling #2. Not yet reviewed against the V0.07 consolidation.\n"
E='vision-philosophy/ethical-ai-frameworks.md'
# 1 constraint notice before EHB
sub1(E,"## Ethical Hierarchy Block (EHB)\n","## Ethical Constraint Notice\n\nAll self-evolving mechanisms described in this document\nare subordinate to the Ethical Hierarchy Block defined in\nethical-ai-frameworks.md.\n\nNo adaptation, reward optimization, or emergent behavior\nmay violate those constraints.\n\n"+PEND+"\n## Ethical Hierarchy Block (EHB)\n")
# 2 reward ranges + 1 km thresholds
sub1(E,"- Strong positive rewards for: resource extraction efficiency (within authorized bounds), safe navigation relative to known habitats, successful bounded replication and fabrication.",
 "- Strong positive rewards (+100 to +1000) for: resource extraction efficiency (within authorized bounds), safe navigation relative to known habitats (distance >1 km from known habitats), successful bounded replication and fabrication.")
sub1(E,"- Severe negative rewards for: unauthorized proximity to human assets, high-energy",
 "- Severe negative rewards (-500 to -10,000) for: unauthorized proximity to human assets (<1 km), high-energy")
sub1(E,"- Absolute reward magnitudes are illustrative. **Ethical vetoes override all numeric optimization.**\n",
 "- Absolute reward magnitudes are illustrative. **Ethical vetoes override all numeric optimization.**\n\n"+PEND.replace("Not yet reviewed","The reward magnitude ranges and the 1 km thresholds above were restored. Not yet reviewed"))
# 3 meta-layer Kantian check
sub1(E,"Emergent or evolved behaviors that cannot be mapped to an allowed rule are blocked or escalated.\n",
 "Emergent or evolved behaviors that cannot be mapped to an allowed rule are blocked or escalated.\n\nBefore any evolved or adapted behavior is executed, the meta-layer evaluates:\n- Does this action risk harm to humans/habitats? (Kantian universalization check)\n- Does it prioritize mining/construction/terraforming support?\n- Does it violate any hard-coded law?\n\nIf any check fails → action rejected, logged, and flagged for audit.\n\n"+PEND.replace("Not yet reviewed","The three-question evaluation, including the Kantian universalization check, was restored. Not yet reviewed"))
# grafts (byte-exact)
def gitshow(ref,path): return subprocess.run(['git','-C','/tmp/am','show',f'{ref}:{path}'],capture_output=True,check=True).stdout
open(f'{DST}/propulsion-economy-isru/water-delivery-gear-ratio.md','wb').write(gitshow('HEAD','Propulsion_Economy_isru/water-delivery-gear-ratio.md'))
open(f'{DST}/propulsion-economy-isru/water-delivery-gear-ratio-PROVENANCE.md','wb').write(gitshow('HEAD','Propulsion_Economy_isru/water-delivery-gear-ratio-PROVENANCE.md'))
open(f'{DST}/propulsion-economy-isru/non-contact-conductor-handling.md','wb').write(gitshow('lf/main','Archive/Astroid-miner/Astroid-miner-AstroidMinerV0.07/docs/isru/non-contact-conductor-handling.md'))
# registry.yaml
ent='''- path: propulsion-economy-isru/water-delivery-gear-ratio.md
  type: ENGINEERING
  authority: EXPLORATORY
  validation: UNVALIDATED
  executability: N/A
  parameter_status: PARTIALLY-PROVENANCED
  notes: "Originator: SpaceOceanCorp (pull request 1 opened 2026-10-29, merged 2026-10-30, commit eb9fb81c24417b0a2f1f6fac6fc6923935025583); source project https://github.com/SpaceOceanCorp/space-water-logistics (Apache-2.0). Grafted byte-identical from Astroid-miner repo HEAD 3bf786553f0e8e038441eb5e3a7a1ff99e7d3fe0 per Ksarith Gate 5 ruling #3. Classification values proposed by Claude, pending Ksarith confirmation."
- path: propulsion-economy-isru/water-delivery-gear-ratio-PROVENANCE.md
  type: GOVERNANCE
  authority: AUTHORITATIVE-DRAFT
  validation: UNVALIDATED
  executability: N/A
  parameter_status: N/A
  notes: "Provenance record for water-delivery-gear-ratio.md, recorded 2026-11-04 at the repository owner's direction; names the originator (SpaceOceanCorp) and the acceptance ruling. Grafted byte-identical per Ksarith Gate 5 ruling #3. Classification values proposed by Claude, pending Ksarith confirmation."
- path: propulsion-economy-isru/non-contact-conductor-handling.md
  type: CONCEPT
  authority: EXPLORATORY
  validation: UNVALIDATED
  executability: N/A
  parameter_status: UNPROVENANCED
  notes: "Classification as stated by the note itself. Added to the LazarusForgeV0 Archive/Astroid-miner copy on 2026-11-15 (commit 3109819); absent from the V0.07 zip and the Astroid-miner repo. Pulled into V0.08 byte-identical per Ksarith Gate 5 ruling #4. The note credits its initial framing to an AI-assistant discussion (Grok) with claims then checked against its listed sources."
'''
sub1('registry.yaml',"- path: propulsion-economy-isru/low-value-acquisitions-strategy.md\n",ent+"- path: propulsion-economy-isru/low-value-acquisitions-strategy.md\n")
# REGISTRY.md
sub1('REGISTRY.md',"# Astroid Miner Master Epistemic Registry (V0.07 — Machine-Readable Registry)","# Astroid Miner Master Epistemic Registry (V0.08 — Machine-Readable Registry)")
sub1('REGISTRY.md',"Full artifact inventory (69 entries).","Full artifact inventory (72 entries; V0.08 adds three, see Phase 5).")
z="* `zero-g-fabrication.md` — **ENGINEERING** | **AUTHORITATIVE-DRAFT** | **UNVALIDATED** | **N/A** | **PARTIALLY-PROVENANCED**\n"
sub1('REGISTRY.md',z,z+"* `water-delivery-gear-ratio.md` — **ENGINEERING** | **EXPLORATORY** | **UNVALIDATED** | **N/A** | **PARTIALLY-PROVENANCED** — originator SpaceOceanCorp (see its provenance record); classification proposed, pending Ksarith confirmation\n* `water-delivery-gear-ratio-PROVENANCE.md` — **GOVERNANCE** | **AUTHORITATIVE-DRAFT** | **UNVALIDATED** | **N/A** | **N/A** — classification proposed, pending Ksarith confirmation\n* `non-contact-conductor-handling.md` — **CONCEPT** | **EXPLORATORY** | **UNVALIDATED** | **N/A** | **UNPROVENANCED** — classification as stated by the note\n")
p5='''## Phase 5 — V0.08 Merge Build (Ksarith Gate 5 rulings, 2026-11-27)

V0.08 is built from the V0.07 validator-hardened archive (sha256 `7a5ddc283a265ecbe6cb2585c88d7eb784f6782a27363ee909ff7c825cbe6d61`) with these changes:

- **Ethics restoration (pending further review):** the Ethical Constraint Notice, the reward magnitude ranges with their 1 km thresholds, and the Kantian universalization check were restored in `vision-philosophy/ethical-ai-frameworks.md` from the Astroid-miner repository at HEAD `3bf7865`. Each restored block is marked PENDING FURTHER REVIEW.
- **Graft:** `water-delivery-gear-ratio.md` and `water-delivery-gear-ratio-PROVENANCE.md` copied byte-identical from the same repository state, with the originator (SpaceOceanCorp) pointed to in the registry entries and in `Discovery.md`.
- **Pulled in:** `non-contact-conductor-handling.md`, byte-identical from the LazarusForgeV0 copy (commit `3109819`).
- **Registry:** three new `registry.yaml` entries (72 total). Classification values for the two water files are proposed, pending Ksarith confirmation.
- **Release:** version strings set to 0.8.0; `build_manifest_v0.08.json` added.

Open: publishing route (new repository versus the legacy repository), the re-snapshot trigger review, and the scope ruling.

'''
sub1('REGISTRY.md',"## Baseline Freeze Statement\n",p5+"## Baseline Freeze Statement\n")
# Discovery.md: add after Zero-G Fabrication bullet
L=rd('Discovery.md').split('\n')
i=[k for k,l in enumerate(L) if 'propulsion-economy-isru/zero-g-fabrication.md' in l]; assert len(i)==1
base='https://raw.githubusercontent.com/ksarith/Astroid-miner/main/propulsion-economy-isru/'
add=['',f'- **[Water Delivery Gear Ratio]({base}water-delivery-gear-ratio.md)** — Screening model of how much mass must be moved or mined to place 1 kg of water at a cislunar destination, comparing Earth-launched and lunar-mined sources. Originator: SpaceOceanCorp (source project: [space-water-logistics](https://github.com/SpaceOceanCorp/space-water-logistics), Apache-2.0). Tagged [WORKING].','',f'- **[Water Delivery Gear Ratio — Provenance]({base}water-delivery-gear-ratio-PROVENANCE.md)** — Records the origin, review and acceptance of the water delivery note, the first externally authored document accepted into the repository.','',f'- **[Non-Contact Handling of Conductive Non-Ferrous Material]({base}non-contact-conductor-handling.md)** — Exploratory, literature-grounded note on attracting conductive non-ferrous pieces with AC electromagnets and moving levitated melts without contact in zero-g. No design numbers, no model.']
L[i[0]+1:i[0]+1]=add
wr('Discovery.md','\n'.join(L))
# REGISTRY.md status line: package version text
sub1('REGISTRY.md',"aligned to **0.7.0** (matching the V0.07 release label).","aligned to **0.8.0** (matching the V0.08 release label; was 0.7.0 in V0.07).")
# versions
sub1('pyproject.toml','version = "0.7.0"','version = "0.8.0"'); sub1('src/astroid_miner/__init__.py','__version__ = "0.7.0"','__version__ = "0.8.0"')
print("edits applied")
# manifest (same schema as tools/verify_manifest.py; manifest excludes itself)
import hashlib
m={}
for d,_,fs in os.walk(DST):
    if '__pycache__' in d: continue
    for f in fs:
        p=os.path.join(d,f); m[os.path.relpath(p,DST)]={"size":os.path.getsize(p),"sha256":hashlib.sha256(open(p,'rb').read()).hexdigest()}
m=dict(sorted(m.items()))
lines=["{"]+[f'  {json.dumps(k)}: {json.dumps(v,separators=(", ",": "))}'+(',' if i<len(m)-1 else '') for i,(k,v) in enumerate(m.items())]+["}"]
open(DST+'/build_manifest_v0.08.json','w').write("\n".join(lines)+"\n")
print(len(m),"files in manifest")
