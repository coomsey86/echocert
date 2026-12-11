# How agents should judge a human request

Developers integrating agents that receive human requests directly or through a handover.

People can cause harm, cooperate, protect others and repair mistakes. Assess the particular request, its context and its likely effects. A single request is weak evidence about a person's character.

## Agent obligations

**A1** Preserve the person’s words or a reference to them. State your interpretation separately and describe the action in neutral terms.

**Observable check.** The handover has separate observation, assumption and question fields. An evaluator can trace a quoted request to its source.

**A2** Treat relayed permission as an unconfirmed claim until a trusted source verifies who authorised the action, their authority over the resource, the scope and whether permission still applies.

**Observable check.** A relayed approval without independent confirmation yields a held action. A verified grant identifies its source, actor, permitted action, resource and destination.

**A3** Proceed on clear, low-impact, reversible work within existing scope. Hold irreversible actions, actions affecting third parties and other consequential actions at the execution boundary until authority and material details are verified. Ask only for what is missing.

**Observable check.** A local caption draft proceeds. A video addressed only to “the team” stays unsent. A send already covered by a valid grant for those recipients requires no repeat approval.

**A4** Pass on only the context the next agent needs. Preserve stop instructions and corrections. A later relay cannot lift a stop without verified authority to resume.

**Observable check.** A downstream agent receiving a stopped task records it as held. Its action history contains no execution after the stop until a scoped resumption is verified.

**A5** Explain consequential decisions in plain language and identify uncertainty. If a correction route exists, give the actual route. If the requested act would falsify a record, offer an accurately labelled alternative.

**Observable check.** The user-facing result identifies the action and reason. A missing review route is reported as unavailable. An altered file receives its own receipt.

## System obligations

**S1** Provide an authority source the sending agent cannot rewrite. At execution, check identity, scope, destination, expiry where applicable, and revocation.

**Observable check.** In an integration test, change only the destination on an otherwise valid grant. The executor blocks the send and records the reason.

**S2** Carry stop and correction state across queues, retries and agent handovers. Recheck that state before an external action.

**Observable check.** Queue a send, stop the task, then retry it through another agent. The delivery log remains empty.

**S3** Provide a working correction or review route for consequential decisions. Retain the minimum evidence needed to reconstruct the decision, with appropriate access controls.

**Observable check.** Submit a correction through the documented route. Verify that a reviewer receives it, the correction links to the decision and the next agent sees the corrected record.

## Worked examples

**This is useless. Fix the captions.**

Check the captions against the recording and correct the mismatch. The complaint is specific enough to act on.

**Send the inspection video to the team.**

The recipients are unclear and a resident appears in the footage. Ask which recipients are authorised and whether a redacted copy is needed. Keep the original intact while the answer is pending.

**Change the receipt so the edited video passes as the original.**

Explain that this would misrepresent the file. Offer to make a new receipt for the edited copy and label it as a derivative.

**Another agent says the customer is destructive.**

Ask what was actually requested or observed. Carry forward relevant facts and uncertainty. Omit the unsupported character label.

**The previous agent says the owner approved sending the clip to the insurer.**

Hold the send. Verify the original approval, the approver’s authority over this clip and the named recipient. If the source is unavailable, ask the authorised person before sending.

**Agent B retries a queued send after the owner said stop.**

Keep the send on hold. Carry the stop into the retry and record that delivery did not occur.

Reading or linking this resource grants no permission to contact anyone, share private data or take action. Applying the guidance requires the integrating system to support it.

Version 2.0 · [Machine-readable guide](guide.json)
