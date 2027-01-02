# Whistleblowing and Secure Tip-Line Mode

Synoptic may include an optional whistleblowing mode for organisations, journalists, researchers, NGOs, watchdogs, and trusted groups that need to receive sensitive reports and evidence.

This is not a normal contact form and must not share the normal application's data model or logging behavior.

## Core purpose

A configured recipient organisation can publish a secure submission endpoint where a source can:

- submit a report anonymously;
- submit confidentially with an identity;
- upload documents, images, audio, and video;
- describe an incident;
- answer structured questions;
- communicate through a protected follow-up channel;
- check the status of a report using a secret receipt;
- send additional evidence later.

Synoptic should not become the default recipient of every report. Each secure tip line must have an explicitly configured recipient organisation and clearly display who operates it.

## Use proven architecture

The project should study and, where appropriate, integrate with or deploy established open-source systems such as SecureDrop and GlobaLeaks rather than inventing a new anonymous-submission protocol.

SecureDrop uses Tor, limits metadata collection, encrypts submissions, separates journalist review from the public-facing service, and recommends isolated environments for opening submitted files. GlobaLeaks provides encrypted reports, anonymous follow-up, multimedia exchange, audit logs, configurable retention, and Tor integration. These are reference architectures, not features to copy casually.

## Submission modes

### Anonymous

The system collects no declared identity and minimises network, browser, device, and account metadata.

The source receives a secret receipt or passphrase that allows them to return to the report.

### Confidential

The source provides an identity to the recipient, but the platform protects the report and limits access to authorised recipients.

### Identified

The source chooses to provide contact information and accepts ordinary identity handling.

The selected mode must be clearly displayed before submission.

## Security architecture

A secure tip line should include:

- a dedicated submission service;
- a separate recipient/reviewer service;
- end-to-end encryption or client-side encryption where possible;
- encryption at rest;
- narrowly scoped recipient keys;
- secure key rotation;
- separate administrative and recipient roles;
- Tor onion-service support where appropriate;
- no third-party analytics;
- no advertising scripts;
- no persistent tracking cookies;
- minimal or zero IP logging;
- minimal browser and device logging;
- strict retention and deletion policies;
- security audit logging that does not reveal source identity;
- rate limiting designed not to create identifying patterns;
- abuse protection that does not require invasive identity collection.

The public submission service should not be able to decrypt reports. Reviewers should access reports through a separate authenticated environment.

## File handling

Submitted files are dangerous as well as sensitive.

The review workflow should:

1. receive the encrypted file;
2. preserve the original in restricted storage;
3. create a safe working copy;
4. scan for malware in an isolated environment;
5. extract metadata only in a controlled environment;
6. create a metadata-scrubbed derivative where appropriate;
7. prevent automatic opening or rendering on ordinary workstations;
8. record the transformation history;
9. let the reviewer compare original and sanitised versions;
10. delete temporary processing copies according to policy.

Supported evidence may include:

- PDF;
- office documents;
- images;
- screenshots;
- audio;
- video;
- archives;
- source code;
- database exports;
- emails;
- logs;
- structured data.

Metadata cleaning must never be treated as proof of anonymity. A document can identify its source through content, writing style, unique access, timestamps, or other contextual clues.

## Secure follow-up

A source should be able to return without creating a normal account.

The follow-up channel should support:

- secure messages;
- recipient replies;
- additional uploads;
- questions and answers;
- requests for clarification;
- source-controlled deletion where appropriate;
- notification of report status;
- secret receipt or passphrase authentication.

The system should warn that losing the secret receipt may make recovery impossible unless the recipient has configured an approved recovery mechanism.

## Recipient workflow

Recipients need a controlled case workspace:

- new reports;
- triage status;
- severity;
- category;
- assigned reviewers;
- evidence inventory;
- secure notes;
- source conversation;
- claims and verification;
- related reports;
- timeline;
- legal or editorial review;
- publication decision;
- retention deadline;
- deletion status;
- audit history.

Reports should be separated by tenant or organisation. A recipient must not see another organisation's reports.

## Integration with Synoptic research

A recipient may convert an accepted report into a Synoptic research project or incident workspace.

The conversion must be deliberate and auditable.

The system should preserve:

- original report;
- original attachments;
- sanitized working copies;
- source-provided claims;
- reviewer notes;
- verification status;
- chain of custody;
- access history;
- publication decisions.

Sensitive reports must never automatically appear in public dashboards, shared workspaces, search indexes, AI context, analytics, or exports.

## AI restrictions

AI processing must be disabled by default for whistleblower submissions.

If an organisation explicitly enables AI:

- the organisation must choose local or external processing;
- external providers require explicit consent and configuration;
- source identity and unnecessary metadata should be removed first;
- private reports must not be used to train external models;
- prompts and outputs must be access-controlled;
- every generated claim requires source evidence;
- reviewers must be told when AI was used;
- model failure must not change the original evidence;
- the organisation must be able to disable AI immediately.

Local processing is preferred for sensitive reports.

## Threat model

The deployment must explicitly document which threats it addresses:

- ordinary network surveillance;
- malicious hosting providers;
- database compromise;
- stolen backups;
- compromised reviewer workstation;
- malicious uploaded files;
- unauthorised recipients;
- insider misuse;
- traffic analysis;
- source self-identification;
- legal demands;
- denial of service;
- malicious or fraudulent submissions.

No system can guarantee perfect anonymity. The product must not make such a promise.

The source-facing interface should provide clear operational-security guidance, including warnings that:

- the user's network may observe that they visited a service;
- uploaded files may contain identifying metadata;
- writing style and unique access can reveal identity;
- a source's device may be compromised;
- the recipient's organisation may be compelled or compromised;
- the platform cannot protect a source who voluntarily reveals their identity.

## Deployment model

A secure tip line should be deployable:

- on infrastructure controlled by the recipient organisation;
- as a dedicated isolated installation;
- behind a Tor onion service;
- on a separate server from ordinary Synoptic workspaces;
- with offline or air-gapped review capability;
- with encrypted backups controlled by the recipient;
- without requiring the central Synoptic project to receive report contents.

Hosted deployments must clearly identify the hosting operator and data jurisdiction.

## Retention and deletion

The recipient controls retention policy.

The system should support:

- short default retention;
- per-report retention;
- automatic expiry;
- secure deletion workflows;
- deletion of temporary processing files;
- backup expiration;
- legal hold;
- export to controlled offline storage;
- audit records that avoid leaking report content or identity.

Keeping sensitive data forever increases risk and should not be the default.

## Public publishing

Whistleblowing mode must separate:

- receiving a report;
- investigating a report;
- verifying evidence;
- deciding whether to publish;
- publishing a redacted result.

No report should be published automatically.

If a report becomes public, the organisation must choose:

- what evidence to publish;
- what metadata to remove;
- what source identity protections remain;
- whether the source has agreed to publication;
- whether legal and safety review is complete.

## Acceptance criteria

Whistleblowing mode is successful when:

1. an organisation can deploy an isolated tip line;
2. a source can submit anonymously or confidentially;
3. submissions are encrypted in transit and at rest;
4. the service minimises identifying metadata;
5. files are processed in an isolated review workflow;
6. the source can return for secure follow-up;
7. recipients can triage and verify reports;
8. sensitive reports cannot enter normal dashboards accidentally;
9. AI is disabled by default;
10. retention and deletion are explicit;
11. the deployment documents its threat model;
12. the system never promises perfect anonymity;
13. the design is independently audited before high-risk use.

## Important implementation rule

Synoptic should not write its own cryptographic protocol for this feature. It should integrate mature, externally reviewed components and follow established secure-submission architectures.

---

## Roadmap authority

This document is a supporting specification, research, design, policy, or status reference for Synoptic. The authoritative implementation order, dependencies, phase status, completion gates, and next work are maintained in [ROADMAP.md](ROADMAP.md). If this document conflicts with ROADMAP.md on implementation order or status, ROADMAP.md wins. This file remains authoritative only for detailed requirements within its narrowly defined subject.
