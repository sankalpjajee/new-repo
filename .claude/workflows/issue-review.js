export const meta = {
  name: 'issue-review',
  description: 'Decision-grade multi-agent review of a design proposal: recon, parallel review lenses, adversarial verification, gap round, synthesis, red-team.',
  whenToUse:
    'When asked to review a substantial design proposal (a GitHub issue, RFC, or design doc) and you want blocking objections separated from noise, with every finding adversarially checked before it reaches the author. Pass args.dossierPath (canonical text of the proposal), args.issueUrl, args.repoPath (a real checkout to verify claims against), args.outPath (where the review is written).',
  phases: [
    { title: 'Recon', detail: 'ground the fleet in the real codebase and the real external facts' },
    { title: 'Review', detail: 'independent reviewers, one per lens' },
    { title: 'Verify', detail: 'adversarial refutation of each lens batch' },
    { title: 'Deep-verify', detail: 'second, differently-angled check on every surviving blocking finding' },
    { title: 'Gaps', detail: 'completeness critics name what the fleet missed' },
    { title: 'Round2', detail: 'targeted reviewers for the named gaps, verified the same way' },
    { title: 'Synthesize', detail: 'write the review document' },
    { title: 'Red-team', detail: 'attack the review itself for overreach and unsupported claims' },
    { title: 'Revise', detail: 'apply the red-team must-fixes' },
  ],
}

// ─────────────────────────────── inputs ───────────────────────────────

// `args` can arrive as an object or as a JSON string depending on how the host serializes it.
// Accept both rather than dying on the difference.
let A = args
if (typeof A === 'string') {
  try {
    A = JSON.parse(A)
  } catch (e) {
    throw new Error(`issue-review: args arrived as a string that is not JSON: ${e.message}`)
  }
}
if (!A || typeof A !== 'object') A = {}

const DOSSIER = A.dossierPath || ''
const ISSUE_URL = A.issueUrl || ''
const REPO = A.repoPath || ''
const OUT = A.outPath || ''
const SUBJECT = A.subject || 'the design proposal'
const GOAL = A.goal || ''

if (!DOSSIER && !ISSUE_URL) throw new Error('issue-review: need args.dossierPath or args.issueUrl')
if (!OUT) throw new Error('issue-review: need args.outPath')

// Caps. Every one of these is logged when it actually truncates work, so a bounded
// run never reads as "we covered everything".
const MAX_FINDINGS_PER_LENS = 6
const DEEP_VERIFY_CAP = budget.total ? Math.max(4, Math.min(12, Math.floor(budget.remaining() / 120000))) : 8
const ROUND2_CAP = 3

// ─────────────────────────── shared grounding ───────────────────────────

const GROUND = `
## Ground rules — identical for every agent on this review fleet

You are reviewing a **design proposal**, not shipped code. The author has built nothing yet and
is asking for agreement on scope first. Your output is merged into one consolidated review that a
maintainer will act on, so it must be decision-grade.

Subject: ${SUBJECT}
${GOAL ? `The proposal's own stated goal — judge it against THIS, not against a project you would rather review:\n${GOAL}\n` : ''}
**Sources of truth, in priority order**
1. The dossier at \`${DOSSIER}\` — Read it first. It is the canonical reconstruction of the
   proposal and it labels each section VERBATIM or EXTRACTED.
2. The real checkout at \`${REPO}\` — use Read/Grep/Glob/Bash freely. Any claim about how the
   project works must be verified here and cited as \`path:line\`. Do not speculate about code
   you can open.
3. The live proposal at ${ISSUE_URL} — only if the dossier is unreadable. Load WebFetch via
   ToolSearch ("select:WebFetch") if you do not already hold it.

**Discipline**
- Never invent a quote. Words you attribute to the proposal must appear in the dossier. If your
  point depends on the exact wording of a section the dossier marks EXTRACTED, write
  "needs confirmation against the live issue" in your evidence.
- The dossier's "Confirmed absences" list was checked explicitly. You may rely on it: those
  things really are missing from the proposal.
- A confident wrong finding is worse than no finding. Fewer, harder findings beat more, softer
  ones. You will be adversarially refuted by another agent, so do not bluff.
- Every finding must (a) name the specific design element it attacks, and (b) describe a concrete
  way the proposal fails if the author changes nothing. "Consider also thinking about X" is not a
  finding and will be dropped.
- Do not summarize the proposal back. The maintainer has read it.
- Distinguish "this is wrong" from "this is unspecified". Both are legitimate; label them
  correctly via severity, and remember an unspecified detail in a design proposal is only
  blocking if the design cannot be evaluated without it.
`

// ─────────────────────────────── schemas ───────────────────────────────

const SEVERITY = { type: 'string', enum: ['blocking', 'major', 'minor', 'question'] }
const CONFIDENCE = { type: 'string', enum: ['high', 'medium', 'low'] }

const FINDINGS_SCHEMA = {
  type: 'object',
  additionalProperties: false,
  required: ['findings'],
  properties: {
    findings: {
      type: 'array',
      maxItems: MAX_FINDINGS_PER_LENS,
      items: {
        type: 'object',
        additionalProperties: false,
        required: ['title', 'severity', 'target', 'claim', 'evidence', 'failure_scenario', 'fix', 'confidence'],
        properties: {
          title: { type: 'string', maxLength: 140 },
          severity: SEVERITY,
          target: { type: 'string', description: 'the exact design element attacked, e.g. "d_numeric axis" or "acceptance target rho>=0.90"' },
          claim: { type: 'string', description: 'the defect, in one or two sentences' },
          evidence: { type: 'string', description: 'why it is true: dossier quote, path:line citation, or a computed result' },
          failure_scenario: { type: 'string', description: 'concrete: what breaks, when, with what consequence' },
          fix: { type: 'string', description: 'the smallest change that resolves it' },
          confidence: CONFIDENCE,
        },
      },
    },
    strengths: {
      type: 'array', maxItems: 3,
      items: { type: 'string', description: 'a specific thing the proposal gets right that a reviewer might wrongly attack' },
    },
    notes_for_synthesis: { type: 'string' },
  },
}

const REFUTE_BATCH_SCHEMA = {
  type: 'object',
  additionalProperties: false,
  required: ['verdicts'],
  properties: {
    verdicts: {
      type: 'array',
      items: {
        type: 'object',
        additionalProperties: false,
        required: ['title', 'refuted', 'reason'],
        properties: {
          title: { type: 'string', description: 'copy the finding title verbatim so it can be matched' },
          refuted: { type: 'boolean' },
          reason: { type: 'string' },
          severity_adjustment: { type: 'string', enum: ['raise', 'keep', 'lower'] },
          corrected_claim: { type: 'string', description: 'if the finding is directionally right but stated wrongly, the corrected version' },
        },
      },
    },
  },
}

const DEEP_SCHEMA = {
  type: 'object',
  additionalProperties: false,
  required: ['survives', 'reason'],
  properties: {
    survives: { type: 'boolean' },
    reason: { type: 'string' },
    sharpened_claim: { type: 'string' },
    sharpened_fix: { type: 'string' },
    severity_should_be: SEVERITY,
  },
}

const GAPS_SCHEMA = {
  type: 'object',
  additionalProperties: false,
  required: ['missed_angles'],
  properties: {
    missed_angles: {
      type: 'array', maxItems: 4,
      items: {
        type: 'object',
        additionalProperties: false,
        required: ['angle', 'why_it_matters', 'reviewer_prompt'],
        properties: {
          angle: { type: 'string', maxLength: 80 },
          why_it_matters: { type: 'string' },
          reviewer_prompt: { type: 'string', description: 'a complete, self-contained remit for a reviewer to investigate this angle' },
        },
      },
    },
    fleet_assessment: { type: 'string', description: 'where the existing findings are weakest or most likely to be wrong' },
  },
}

const RECON_SCHEMA = {
  type: 'object',
  additionalProperties: false,
  required: ['digest'],
  properties: {
    digest: { type: 'string', description: 'the findings, dense, written for other agents to consume' },
    answers: {
      type: 'array',
      items: {
        type: 'object',
        additionalProperties: false,
        required: ['question', 'answer', 'evidence'],
        properties: {
          question: { type: 'string' },
          answer: { type: 'string' },
          evidence: { type: 'string', description: 'path:line, URL, or "could not determine"' },
        },
      },
    },
    corrections: {
      type: 'array',
      items: { type: 'string', description: 'any claim in the proposal that this recon shows is factually wrong or stale' },
    },
  },
}

const REDTEAM_SCHEMA = {
  type: 'object',
  additionalProperties: false,
  required: ['must_fix', 'verdict_is_defensible'],
  properties: {
    verdict_is_defensible: { type: 'boolean' },
    must_fix: {
      type: 'array',
      items: {
        type: 'object',
        additionalProperties: false,
        required: ['quote', 'problem', 'replacement'],
        properties: {
          quote: { type: 'string', description: 'the text in the review document that is wrong or overreaching' },
          problem: { type: 'string' },
          replacement: { type: 'string' },
        },
      },
    },
    tone_assessment: { type: 'string' },
    missing_from_review: { type: 'array', items: { type: 'string' } },
  },
}

// ─────────────────────────────── helpers ───────────────────────────────

const SEV_RANK = { blocking: 3, major: 2, minor: 1, question: 0 }
const RANK_SEV = ['question', 'minor', 'major', 'blocking']

function norm(s) {
  return String(s == null ? '' : s).toLowerCase().replace(/[^a-z0-9 ]+/g, ' ').replace(/\s+/g, ' ').trim()
}
function keyOf(f) {
  return norm(f && f.title).split(' ').slice(0, 8).join(' ')
}
function bump(sev, adj) {
  const r = SEV_RANK[sev] == null ? 1 : SEV_RANK[sev]
  if (adj === 'raise') return RANK_SEV[Math.min(3, r + 1)]
  if (adj === 'lower') return RANK_SEV[Math.max(0, r - 1)]
  return sev
}
function bySeverity(a, b) {
  const d = (SEV_RANK[b.severity] || 0) - (SEV_RANK[a.severity] || 0)
  if (d !== 0) return d
  return String(a.title).localeCompare(String(b.title))
}

// One lens -> findings. Used by both the main round and the gap round.
async function runLens(lens, digest) {
  return agent(
    `${GROUND}

## Your lens: ${lens.key}

${lens.remit}

Investigate, then report at most ${MAX_FINDINGS_PER_LENS} findings through your lens only —
other agents cover the other lenses, so do not broaden. If your lens turns up nothing real,
return an empty findings array; that is a valid and useful answer.

## Recon already done for you (verified; reuse it, do not redo it)
${digest}`,
    { label: `review:${lens.key}`, phase: lens.phase || 'Review', schema: FINDINGS_SCHEMA }
  )
}

// A lens's whole finding batch, adversarially refuted in one pass by an agent that never
// saw the reviewer's reasoning.
async function refuteBatch(review, lens, digest, phase) {
  if (!review || !review.findings || review.findings.length === 0) return review
  const listed = review.findings
    .map((f, i) => `### Finding ${i + 1}: ${f.title}
- severity claimed: ${f.severity}
- target: ${f.target}
- claim: ${f.claim}
- evidence offered: ${f.evidence}
- failure scenario: ${f.failure_scenario}
- proposed fix: ${f.fix}`)
    .join('\n\n')

  const verdicts = await agent(
    `${GROUND}

## Your job: refute, not review

Another agent reviewed ${SUBJECT} through the "${lens.key}" lens and produced the findings below.
You did not see its reasoning and you owe it nothing. For each finding, try hard to REFUTE it.

A finding is refuted if any of these hold:
- The technical claim is false, or true only under conditions the proposal does not impose.
- It attacks something the proposal does not actually say (check the dossier — reviewers
  hallucinate design elements that are not there).
- The proposal already handles it elsewhere, or it is explicitly out of scope for v0.
- It is a real-but-trivial nit dressed up as a defect, or it is unfalsifiable.
- It is only true if you assume the author will make an obvious mistake that nothing in the
  proposal commits them to.

Verify against the checkout at \`${REPO}\` and the dossier. Where a finding makes a numerical or
mathematical claim, check it — run Python in \`${REPO}\` or anywhere convenient if that settles it.

**Default to refuted=true when you cannot substantiate the finding.** Surviving findings must be
ones you actively failed to break. Copy each title verbatim so verdicts can be matched. If a
finding is directionally right but overstated or misstated, set refuted=false and supply
corrected_claim plus severity_adjustment.

${listed}

## Recon context
${digest}`,
    { label: `verify:${lens.key}`, phase: phase || 'Verify', schema: REFUTE_BATCH_SCHEMA }
  )

  if (!verdicts || !verdicts.verdicts) {
    log(`verify:${lens.key} returned nothing — keeping its ${review.findings.length} findings unverified`)
    return { ...review, findings: review.findings.map((f) => ({ ...f, verified: 'unverified' })) }
  }

  const byTitle = new Map()
  for (const v of verdicts.verdicts) byTitle.set(norm(v.title), v)

  const kept = []
  let killed = 0
  for (const f of review.findings) {
    const v = byTitle.get(norm(f.title))
    if (v && v.refuted) {
      killed++
      continue
    }
    kept.push({
      ...f,
      lens: lens.key,
      severity: v ? bump(f.severity, v.severity_adjustment) : f.severity,
      claim: v && v.corrected_claim ? v.corrected_claim : f.claim,
      verified: v ? 'survived-refutation' : 'unmatched-verdict',
      refuter_note: v ? v.reason : '',
    })
  }
  if (killed) log(`verify:${lens.key} — ${killed} of ${review.findings.length} findings refuted and dropped`)
  return { ...review, findings: kept }
}

// ─────────────────────────────── Recon ───────────────────────────────
// Barrier is correct here: every reviewer needs all three recon digests, and redoing this
// research inside 11 reviewers would be 11x the cost and 11x the chance of divergence.

phase('Recon')
log('Recon: grounding the fleet in the real repo and the real external facts')

const RECON_TASKS = A.reconTasks || []

const recon = (
  await parallel(
    RECON_TASKS.map((t) => () =>
      agent(`${GROUND}\n\n## Your job: recon, not review\n\n${t.remit}\n\nProduce a digest that other agents will consume as fact. Be dense. Cite \`path:line\` or URLs for everything. Where you cannot determine something, say so explicitly rather than guessing — a reviewer downstream will otherwise treat your guess as verified.`, {
        label: `recon:${t.key}`,
        phase: 'Recon',
        schema: RECON_SCHEMA,
      })
    )
  )
).filter(Boolean)

if (recon.length === 0) throw new Error('issue-review: all recon agents failed; aborting rather than reviewing blind')
if (recon.length < RECON_TASKS.length) log(`Recon: ${RECON_TASKS.length - recon.length} of ${RECON_TASKS.length} agents failed — reviewers will run with partial grounding`)

const digest = recon
  .map((r, i) => {
    const q = (r.answers || []).map((a) => `- Q: ${a.question}\n  A: ${a.answer}\n  evidence: ${a.evidence}`).join('\n')
    const c = (r.corrections || []).map((x) => `- ${x}`).join('\n')
    return `### Recon ${i + 1}: ${(RECON_TASKS[i] && RECON_TASKS[i].key) || 'unknown'}
${r.digest}
${q ? `\n**Answered:**\n${q}` : ''}${c ? `\n**Corrections to the proposal:**\n${c}` : ''}`
  })
  .join('\n\n')

log(`Recon complete (${recon.length} agents). Fanning out ${(A.lenses || []).length} review lenses.`)

// ────────────────────── Review + Verify (pipelined) ──────────────────────
// No barrier between review and verify: each lens's findings go straight into refutation
// while other lenses are still reading. Wall-clock is the slowest single chain.

phase('Review')

const LENSES = A.lenses || []
if (LENSES.length === 0) throw new Error('issue-review: args.lenses is empty')

const reviewed = (
  await pipeline(
    LENSES,
    (lens) => runLens(lens, digest),
    (review, lens) => refuteBatch(review, lens, digest, 'Verify')
  )
).filter(Boolean)

// ─────────────────────────── dedup (plain code) ───────────────────────────
// Genuinely needs every lens's output at once: two lenses often find the same defect from
// different directions, and the merged record should say so.

const merged = new Map()
for (const r of reviewed) {
  for (const f of r.findings || []) {
    const k = keyOf(f)
    if (!k) continue
    const prior = merged.get(k)
    if (!prior) {
      merged.set(k, { ...f, found_by: [f.lens] })
      continue
    }
    prior.found_by = Array.from(new Set([...(prior.found_by || []), f.lens]))
    if ((SEV_RANK[f.severity] || 0) > (SEV_RANK[prior.severity] || 0)) prior.severity = f.severity
    if (String(f.evidence || '').length > String(prior.evidence || '').length) prior.evidence = f.evidence
  }
}
const unique = Array.from(merged.values()).sort(bySeverity)
const strengths = reviewed.flatMap((r) => r.strengths || [])
log(`Verified findings: ${unique.length} unique after dedup (${unique.filter((f) => f.severity === 'blocking').length} blocking, ${unique.filter((f) => f.severity === 'major').length} major)`)

// ───────────────────────────── Deep-verify ─────────────────────────────
// Second pass on the findings that carry the review. Each gets a DIFFERENT adversarial angle
// than the batch refuter used — redundancy catches bluffing, diversity catches wrong framing.

phase('Deep-verify')

const ANGLES = [
  'Does this actually break the proposal\'s stated goal, or is it a real defect in something the goal does not depend on? Be concrete about which.',
  'Is there a cheap, obvious fix the author would apply in ten minutes — making this a footnote rather than a finding? If so the finding should not be blocking.',
  'Is the technical or mathematical claim literally true? Compute it, run it, or derive it. If it is approximately true but the stated numbers are wrong, say exactly what the right numbers are.',
  'Would the author reasonably reply "that is already handled / already out of scope / you misread the design"? Argue their side as strongly as you can before ruling.',
]

const heavy = unique.filter((f) => f.severity === 'blocking' || f.severity === 'major')
const toDeep = heavy.slice(0, DEEP_VERIFY_CAP)
if (heavy.length > toDeep.length) log(`Deep-verify cap: checking ${toDeep.length} of ${heavy.length} blocking/major findings; ${heavy.length - toDeep.length} ship with single verification only`)

const deepResults = await parallel(
  toDeep.map((f, i) => () =>
    agent(
      `${GROUND}

## Your job: a second, independent adversarial check on one finding

This finding already survived one refutation attempt. Do not repeat that attempt. Your specific
angle is:

**${ANGLES[i % ANGLES.length]}**

## The finding
- title: ${f.title}
- severity: ${f.severity}
- target: ${f.target}
- claim: ${f.claim}
- evidence: ${f.evidence}
- failure scenario: ${f.failure_scenario}
- proposed fix: ${f.fix}
- first refuter's note: ${f.refuter_note || '(none)'}

Verify independently against the dossier and \`${REPO}\`. Return survives=false if your angle
defeats it. If it survives but should be stated differently or at a different severity, supply
sharpened_claim / sharpened_fix / severity_should_be. Sharpening is the common case — most real
findings are stated too broadly on the first pass.

## Recon context
${digest}`,
      { label: `deep:${String(f.title).slice(0, 40)}`, phase: 'Deep-verify', schema: DEEP_SCHEMA, effort: 'high' }
    ).then((v) => ({ f, v }))
  )
)

const deepByKey = new Map()
for (const r of deepResults.filter(Boolean)) deepByKey.set(keyOf(r.f), r.v)

let deepKilled = 0
const confirmed = []
for (const f of unique) {
  const v = deepByKey.get(keyOf(f))
  if (!v) {
    confirmed.push(f)
    continue
  }
  if (!v.survives) {
    deepKilled++
    continue
  }
  confirmed.push({
    ...f,
    claim: v.sharpened_claim || f.claim,
    fix: v.sharpened_fix || f.fix,
    severity: v.severity_should_be || f.severity,
    verified: 'double-verified',
    deep_note: v.reason,
  })
}
confirmed.sort(bySeverity)
if (deepKilled) log(`Deep-verify killed ${deepKilled} further findings`)
log(`Confirmed: ${confirmed.length} findings (${confirmed.filter((f) => f.severity === 'blocking').length} blocking)`)

// ──────────────────────────── Gaps → Round 2 ────────────────────────────
// What did 11 lenses plus two verification passes still not look at? The critics' output
// becomes real work, not a paragraph in the report.

phase('Gaps')

const findingsDigest = confirmed
  .map((f) => `- [${f.severity}] ${f.title} (${(f.found_by || []).join(', ')}) — ${f.claim}`)
  .join('\n')

const critics = (
  await parallel([
    () =>
      agent(
        `${GROUND}

## Your job: name what this fleet missed

${LENSES.length} reviewers covered these lenses: ${LENSES.map((l) => l.key).join(', ')}.
Every finding below survived two independent refutation attempts.

${findingsDigest || '(no findings survived)'}

Ask: what dimension of ${SUBJECT} did nobody examine? What claim in the proposal is still
unchecked? What would a domain expert notice immediately that this fleet did not? What would make
this project fail in a way none of these findings predict?

Name at most 4 genuinely uncovered angles. Do not restate an angle already covered above under a
new name — that is worse than returning an empty list. For each, write a complete self-contained
remit a fresh reviewer could act on without seeing this conversation.`,
        { label: 'critic:coverage', phase: 'Gaps', schema: GAPS_SCHEMA }
      ),
    () =>
      agent(
        `${GROUND}

## Your job: find where this review is weakest

Every finding below survived two refutation attempts. Assume at least one is still wrong, and
assume the review as a whole has a systematic bias — reviewers reward finding problems, so fleets
like this one over-report unspecified details as defects and under-report whether the design's
core bet is sound.

${findingsDigest || '(no findings survived)'}

Identify the angles that would correct that bias: what would a reviewer who WANTED this proposal
to succeed investigate that nobody did? Is the central design bet actually right, and did anyone
check it rather than the details around it? Name at most 4 such angles with complete remits.`,
        { label: 'critic:bias', phase: 'Gaps', schema: GAPS_SCHEMA }
      ),
  ])
).filter(Boolean)

const angleSeen = new Set(LENSES.map((l) => norm(l.key)))
const round2 = []
for (const c of critics) {
  for (const m of c.missed_angles || []) {
    const k = norm(m.angle).split(' ').slice(0, 5).join(' ')
    if (!k || angleSeen.has(k)) continue
    angleSeen.add(k)
    round2.push({ key: `gap:${m.angle}`.slice(0, 48), remit: `${m.reviewer_prompt}\n\nWhy this matters: ${m.why_it_matters}`, phase: 'Round2' })
  }
}
const round2Run = round2.slice(0, ROUND2_CAP)
if (round2.length > round2Run.length) log(`Round2 cap: running ${round2Run.length} of ${round2.length} gap angles; skipped: ${round2.slice(ROUND2_CAP).map((r) => r.key).join('; ')}`)

phase('Round2')

let round2Findings = []
if (round2Run.length) {
  log(`Round2: ${round2Run.length} targeted reviewers on uncovered angles`)
  const r2 = (
    await pipeline(
      round2Run,
      (lens) => runLens(lens, digest),
      (review, lens) => refuteBatch(review, lens, digest, 'Round2')
    )
  ).filter(Boolean)
  round2Findings = r2.flatMap((r) => (r.findings || []).map((f) => ({ ...f, found_by: [f.lens], verified: 'survived-refutation' })))
  for (const f of round2Findings) {
    const k = keyOf(f)
    if (!merged.has(k)) confirmed.push(f)
  }
  confirmed.sort(bySeverity)
  log(`Round2 added ${round2Findings.length} findings`)
}

const criticAssessments = critics.map((c) => c.fleet_assessment).filter(Boolean)

// ───────────────────────────── Synthesize ─────────────────────────────

phase('Synthesize')

const fullFindings = confirmed
  .map(
    (f, i) => `## F${i + 1}. ${f.title}
- severity: ${f.severity}   confidence: ${f.confidence || 'unstated'}   verification: ${f.verified || 'n/a'}
- found by: ${(f.found_by || [f.lens]).join(', ')}
- target: ${f.target}
- claim: ${f.claim}
- evidence: ${f.evidence}
- failure scenario: ${f.failure_scenario}
- fix: ${f.fix}${f.deep_note ? `\n- deep-verify note: ${f.deep_note}` : ''}${f.refuter_note ? `\n- refuter note: ${f.refuter_note}` : ''}`
  )
  .join('\n\n')

const synth = await agent(
  `${GROUND}

## Your job: write the review

Write the consolidated review of ${SUBJECT} to \`${OUT}\` using the Write tool. Everything below
survived at least one adversarial refutation attempt; findings marked double-verified survived two.

The audience is the proposal's author plus the maintainers who must decide whether to greenlight
it. They have read the proposal. They want to know: is this sound, what must change before code
is written, and what must we (the maintainers) answer.

**Structure**
1. **Verdict** — one short paragraph. Land somewhere real: greenlight, greenlight-with-changes,
   or needs-rework. Say what the proposal gets right first, specifically, and mean it.
2. **Blocking** — things that must be resolved before the generator is written. For each: what
   breaks, why, and the smallest fix. Nothing goes here that is merely unspecified unless the
   design genuinely cannot be evaluated without it.
3. **Major** — things that should change but do not gate starting.
4. **Minor / questions** — brief, batched, one line each. No padding.
5. **Answers we owe the author** — the proposal asks the maintainers direct questions. Where
   recon actually answered one from the codebase, answer it with the \`path:line\` citation. Where
   it needs a human decision, say who decides.
6. **Suggested next step** — the concrete smallest thing that de-risks the project fastest.

**Style**
- Write as one reviewer with one voice. Never mention agents, lenses, phases, or this process.
- Specific and falsifiable. Every claim traceable to the dossier or a \`path:line\` cite.
- Merge findings that are the same objection from different directions.
- Do not inflate severity to seem thorough, and do not soften a real blocker to seem agreeable.
- Markdown, no H1 above the title, tables only where they beat prose. Aim for something a
  maintainer reads end to end — dense, not long.
- If a finding needs confirmation against the live issue, mark it inline rather than dropping it.

## Verified findings
${fullFindings || '(none survived verification — say so plainly and explain what that means)'}

## Strengths the reviewers flagged
${strengths.map((s) => `- ${s}`).join('\n') || '(none flagged)'}

## Where the fleet judged itself weakest
${criticAssessments.map((s) => `- ${s}`).join('\n') || '(no assessment)'}

## Recon (use these citations; they are verified)
${digest}

Write the file, then return a one-paragraph summary of the verdict you landed on and the count of
blocking items.`,
  { label: 'synthesize', phase: 'Synthesize', effort: 'high' }
)

// ───────────────────────── Red-team → Revise ─────────────────────────

phase('Red-team')

const red = await agent(
  `${GROUND}

## Your job: attack the review, not the proposal

Read the review document at \`${OUT}\`. You are the proposal's author's most competent ally. Find
every place the review overreaches, misreads the design, states something it cannot support,
inflates a nit to a blocker, or would waste the author's time.

Check specifically:
- Does every factual claim about the proposal match the dossier? Quote-check them.
- Does every claim about the codebase match \`${REPO}\`? Open the files and check the \`path:line\`
  cites resolve to what the review says they do.
- Is anything in "Blocking" not actually blocking?
- Is the verdict supported by the findings, or does it overshoot them in either direction?
- Are there claims stated as fact that are really predictions?
- Would a maintainer reading this be misled about anything?

Return must_fix entries with the exact quote, the problem, and a replacement. Set
verdict_is_defensible=false only if the top-level verdict itself is wrong.

## Recon context
${digest}`,
  { label: 'red-team', phase: 'Red-team', schema: REDTEAM_SCHEMA, effort: 'high' }
)

phase('Revise')

let revision = null
if (red && ((red.must_fix || []).length > 0 || red.verdict_is_defensible === false)) {
  log(`Red-team: ${(red.must_fix || []).length} must-fix items${red.verdict_is_defensible === false ? ' + verdict challenged' : ''}`)
  revision = await agent(
    `${GROUND}

## Your job: apply the corrections

Edit the review at \`${OUT}\` in place with the Edit tool. A red-team pass found the problems below.
Apply each one: fix the claim, move the item to the right severity, or cut it. Preserve the
document's voice and structure. Do not weaken findings that are correct — only fix what is
actually wrong, and do not add hedging language to survive scrutiny.

${red.verdict_is_defensible === false ? '**The top-level verdict itself was judged wrong. Reconsider and rewrite it to match what the findings actually support.**\n' : ''}
## Must fix
${(red.must_fix || []).map((m, i) => `### ${i + 1}\n- quote: ${m.quote}\n- problem: ${m.problem}\n- replacement: ${m.replacement}`).join('\n\n')}

${(red.missing_from_review || []).length ? `## Also missing from the review\n${red.missing_from_review.map((s) => `- ${s}`).join('\n')}` : ''}
${red.tone_assessment ? `\n## Tone note\n${red.tone_assessment}` : ''}

Return a one-line summary of what you changed.`,
    { label: 'revise', phase: 'Revise', effort: 'high' }
  )
} else {
  log('Red-team found nothing requiring revision')
}

return {
  outPath: OUT,
  verdict_summary: synth,
  counts: {
    recon: recon.length,
    lenses: LENSES.length,
    unique_after_dedup: unique.length,
    deep_verified: toDeep.length,
    confirmed: confirmed.length,
    blocking: confirmed.filter((f) => f.severity === 'blocking').length,
    major: confirmed.filter((f) => f.severity === 'major').length,
    round2_agents: round2Run.length,
  },
  red_team: red ? { must_fix: (red.must_fix || []).length, verdict_defensible: red.verdict_is_defensible } : null,
  revision_summary: revision,
  titles: confirmed.map((f) => `[${f.severity}] ${f.title}`),
}
