---
# zuzu RFC template (see zuzu RFC 0000).
# Copy to rfc/NNNN-short-title.md, fill in every TODO, and delete the
# sections your category does not require (zuzu RFC 0000, Required Sections).

# --- Part 1: fields the build tools use -------------------------------
title: "TODO: Full Title"
abbrev: "TODO: Short Title"
docname: zuzu-rfc-NNNN
category: info              # always "info"
submissiontype: independent # always "independent"
ipr: none                   # always "none"
workgroup: "zuzu"
keyword:
  - zuzu
stand_alone: yes
pi: [toc, sortrefs, symrefs]
date: 2026-12               # year and month of the latest change

author:
  - ins: "TODO: A. Surname"
    name: "TODO: Full Name"
    org: "zuzu"
    email: "TODO: address"

normative:
  # References the reader needs to implement or apply this RFC.

informative:
  # Background references.

# --- Part 2: the RFC's place in the series (ignored by the build) ------
zuzu:
  number: NNNN
  category: standards-track # standards-track | informational | process | experimental
  status: Draft             # Draft | Proposed | Accepted | Final | Rejected | Withdrawn | Superseded
  release: "TODO"           # release described or targeted, e.g. "Prowl 2.3"
  created: 2026-12-01
  updated: 2026-12-01
  updates: []               # numbers of RFCs this one changes in part
  obsoletes: []             # numbers of RFCs this one replaces
  superseded-by:            # filled in by the RFC Editor
  review:                   # "outside" or "self", filled in on acceptance
---

--- abstract

TODO: two or three sentences saying what this RFC defines or describes.

--- middle

# Introduction {#intro}

{::comment}
What is missing or wrong today, and who
is affected. For experimental RFCs, state the goal and the exit criteria here.
An RFC that updates or obsoletes another must specify what changes and why the change was made.
{:/comment}

TODO.

# Conventions and Definitions {#conventions}

{::boilerplate bcp14-tagged}

{::comment}
Keep the boilerplate only if the RFC uses BCP 14 keywords (Standards
Track, Experimental, and Process RFCs that bind people). Define any term
a reader might not know. Terms defined in zuzu RFC 0000 need not be
repeated.
{:/comment}

# Specification {#spec}

{::comment}
The substance of the document. Split it into subsections as needed. Each normative rule
must have a requirement identifier (zuzu RFC 0000, Requirement Identifiers)
written as a definition-list term, with a blank line between rules.
Give an example for every rule that is not obvious.

Informational RFCs describe instead of prescribing, use no identifiers,
and may end with a "Known Issues" subsection.
{:/comment}

## TODO: First Topic {#spec-first}

\[PREFIX-1\]
: TODO: rule text, using BCP 14 keywords.

\[PREFIX-2\]
: TODO: rule text.

# Rationale and Alternatives {#rationale}

{::comment}
Why the design is the way it is, in one paragraph per question. List the
alternatives considered and why each was rejected.
{:/comment}

TODO.

# Compatibility {#compatibility}

{::comment}
What changes for existing programs and for the ABI and what an older program
sees. Experimental RFCs must specify what breaks if this is withdrawn.
{:/comment}

TODO.

# Performance Considerations {#performance}

{::comment}
Costs, with measurements where they exist and whether each operation is
bounded.
{:/comment}

TODO.

# Verification {#verification}

{::comment}
The tests, model-checked properties and other checks that show the
implementation follows this RFC, each tied to the requirement identifiers
it covers.
{:/comment}

TODO.

# Security Considerations {#security}

{::comment}
What an attacker could attempt against what this RFC defines, and why it
fails or what risk remains. "None" is allowed, with a reason.
{:/comment}

TODO.

# Registry Considerations {#registries}

{::comment}
Values this RFC allocates in zuzu registries (system-call numbers, error
codes, object types, rights bits, requirement identifier prefixes), or
"This document allocates no values."
{:/comment}

TODO.

--- back

# Acknowledgments {#acknowledgments}
{:numbered="false"}

TODO, or delete this section.
