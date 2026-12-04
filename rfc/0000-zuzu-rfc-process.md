---
title: "The zuzu RFC Process"
abbrev: "zuzu RFC Process"
docname: zuzu-rfc-0000
category: info
submissiontype: independent
ipr: none
workgroup: "zuzu"
keyword:
  - zuzu
  - process
stand_alone: yes
pi: [toc, sortrefs, symrefs]
date: 2026-12

author:
  - ins: "M. K. TEMUR"
    name: "M. Kağan TEMUR"
    org: "zuzu"
    email: "mkagantemur@zuzukernel.com"

normative:
  # RFC 2119 and RFC 8174 come in with the bcp14 boilerplate below.

informative:
  RFC7322:
  RFC7991:
  PEP1:
    title: "PEP 1 - PEP Purpose and Guidelines"
    target: https://peps.python.org/pep-0001/
    author:
      - org: "Python Software Foundation"
    date: false
  RUST-RFC:
    title: "Rust RFCs"
    target: https://github.com/rust-lang/rfcs
    author:
      - org: "The Rust Project"
    date: false
zuzu:
  number: 0000
  category: process
  status: Proposed
  release: "Prowl 2.3"
  created: 2026-12-04
  updated: 2026-12-04
  updates: []
  obsoletes: []
  superseded-by:
  review: self

---

--- abstract

This document is the cornerstone of the zuzu Request for Comments (RFC) series. It defines what a zuzu RFC is, which changes need one, and how RFCs are numbered, formatted, reviewed, published and changed after publication. It applies to all zuzu RFCs, including this one.

--- middle

# Introduction {#intro}

## Purpose {#purpose}

The zuzu RFCs are technical documents that describe the design of the zuzu microkernel such as its objects, its system-call interface, and the conventions user space relies on. User space depends on kernel behaviour, so that behaviour has to be written down, together with the reasons behind it. Each RFC is also, as the name says, a request for comments: an open invitation for contributors and reviewers to assess the decisions that have been made. RFCs give tests, specifications and later RFCs a stable reference to cite. They are written for readers familiar with operating-system concepts, whether they work on the kernel or write programs for zuzu.

## Relation to IETF RFCs {#ietf}

The zuzu RFCs borrow the format and style of the Internet Engineering Task Force (IETF) RFC series ({{RFC7322}}, {{RFC7991}}) for its proven structure and tooling. They are not IETF documents, they carry no IETF status and are published only by the zuzu project. Their numbers are independent of IETF RFC numbers and this document always writes "zuzu RFC" in full to avoid confusion.

# Conventions and Definitions {#conventions}

## Requirements Language {#bcp14}

{::boilerplate bcp14-tagged}

## Terms {#terms}

RFC:
: Request for Comments. A written document detailing an architecture, an interface, a process or an object.

Author:
: The person who drafts the RFC document, and submits it to an RFC Editor.

RFC Editor:
: The person who checks format and completeness, assigns numbers, changes statuses, publish, and keeps the registries and errata. Currently the project's maintainer.

Reviewer:
: Any reader of the RFC invited by the author or the RFC Editor to scrutinize the architecture described in the RFC.

Implementation:
: The realized version of the architecture described in the RFC.

zuzu:
: The five-object capability-oriented microkernel built for MMU-class architectures. Must always be lowercase, as Zuzu solely refers to the actual cat that inspired the project name.

Prowl:
: Codename for the v2.x versions of the zuzu kernel.

Knead:
: Codename for the v3.x versions of the zuzu kernel (planned).

Pounce:
: Codename for the v4.x versions of the zuzu kernel (planned).

User space:
: Domain of execution less privileged than the kernel that uses the interfaces offered by the kernel.

ABI:
: Short for Application Binary Interface, it is the binary-level contract between user space and the kernel for system-call numbers, register conventions, data layouts and error codes.

# Scope {#scope}

## Changes That Require an RFC {#needs-rfc}

A change requires a zuzu RFC if there is a change in what user space depends on. The following changes MUST NOT be merged before a zuzu RFC document is Accepted:

- Changes to the ABI,
- Changes to the behaviour of system calls and kernel objects,
- Changes to the RFC process or other project-wide processes,
- Changes to conventions that other programs rely on such as a protocol every system service speaks

## Changes That Do Not {#no-rfc}

Not all changes constitute the need for a zuzu RFC document. The following changes do not require an RFC:

- Internal refactors
- Performance work that does not alter behaviour
- Bug fixes that restore specified behaviour
- Drivers
- Tooling
- Documentation
- User-space programs (except conventions other programs depend on)

The user-space libraries (zlibc) do not require RFCs either, since their documentation is kept separately. When it is unclear whether a change requires an RFC, the RFC Editor is tasked with the decision.

# RFC Categories {#categories}

## Standards Track {#cat-std}

Standards Track zuzu RFCs define a contract that the implementation MUST follow. They use BCP 14 keywords to outline the contract. An implementation should be tested against these RFCs. Once these are finalized, they can only be updated or obsoleted by newer RFCs (see {{updates}}).

## Informational {#cat-info}

Informational zuzu RFCs describe an architecture or behaviour of the system without enforcing any contracts. They may contain measurements, design notes, implementation stories and use cases. They do not use any BCP 14 keywords outside of direct quotations of a Standards Track document. They may record known issues of the systems they describe.

## Process {#cat-process}

Process zuzu RFCs are rules for how the project moves forward such as this RFC or any later rules for releases or reviews. They are binding for contributors and not code, so they may use BCP 14 keywords about people.

## Experimental {#cat-exp}

Experimental zuzu RFCs are designs implemented to learn from them, and they may be changed or removed without a new RFC. They are not a part of the stable ABI thus they cannot be expected to stay stable, so programs that rely on these may break. Whatever they add is visible as experimental, for example behind a build option or reserved system-call numbers. They must state the goal and exit criteria, and their lifecycle will end with either being promoted (obsoleted by a Standards Track RFC) or being Withdrawn. Experimental zuzu RFCs have the time-span of the time until the next major release to make their decisions, e.g. an Experimental RFC from zuzu v2.3 must be promoted or withdrawn by zuzu v3.0.

# Lifecycle {#lifecycle}

## Numbering {#numbering}

RFC numbers are four digits long and increase monotonically starting with this document as 0000. They are assigned in increasing order by the RFC Editor when a draft is opened. A number is never reused, including for Rejected and Withdrawn RFCs. The category and release are recorded in the front matter, not in the number.

## Statuses {#statuses}

Draft:
: Has a number and may still get edited, nothing may depend on it yet.

Proposed:
: The author considered it ready for review and submitted it, changes will now address reviews.

Accepted:
: Agreed. Implementation may be merged and for Standards Track, the text is frozen apart from fixes found while implementing.

Final:
: Implemented in a release (Standards Track) or published as is (Informational and Process). The text will never be changed again, and corrections go into errata.

Rejected:
: Declined by the RFC Editor after review and kept, with the reason recorded.

Withdrawn:
: Abandoned by its author, or Experimental but not promoted before its deadline.

Superseded:
: Obsoleted by a newer RFC, named in its front matter.

## Transitions {#transitions}

| From | To | By | When |
|---|---|---|---|
| Draft | Proposed | Author | The author considers the RFC complete. |
| Proposed | Draft | Author or RFC Editor | Review finds it needs major rework. |
| Proposed | Accepted | RFC Editor | Standards Track and Experimental: the acceptance checklist ({{checklist}}) passes and the reviewer rule ({{role-reviewers}}) is met. |
| Proposed | Final | RFC Editor | Informational and Process: the acceptance checklist passes. |
| Proposed | Rejected | RFC Editor | After review; the reason is recorded. |
| Draft or Proposed | Withdrawn | Author | At any time. |
| Accepted | Final | RFC Editor | Standards Track: a release implements it and its conformance tests pass. |
| Accepted | Superseded | RFC Editor | Experimental: the Standards Track RFC that obsoletes it becomes Final. |
| Accepted | Withdrawn | RFC Editor | Experimental: not promoted by its deadline ({{cat-exp}}). |
| Final | Superseded | RFC Editor | The RFC that obsoletes it becomes Final ({{updates}}). |
{: title="Status transitions"}

## Roles {#roles}

### Author {#role-author}

The author drafts the zuzu RFC and answers comments from reviewers of the RFC, and edits the document after reviews. The author may withdraw their RFC while it is a Draft or Proposed, but it will stay in the listings.

### RFC Editor {#role-editor}

The RFC Editor is tasked with assigning the RFC number, checking the format of the document and making sure it adheres to this document. They publish the RFC, change its status and keep the registries and errata. Currently the only RFC Editor is the project maintainer.

### Reviewers {#role-reviewers}

Reviewers will read the zuzu RFC and discuss errors, strengths and weaknesses. They will leave review comments on the pull request of the RFC document. Reviewers are responsible for every comment they submit, including comments produced with automated tools such as LLMs.A Standards Track RFC MUST be reviewed by at least one person other than its author before it is Accepted. While no such reviewer is available, the RFC Editor MAY accept it after the author has reviewed it in full against the acceptance checklist and at least fourteen days have passed since it became Proposed; the front matter then records the review as "self". An outside review made later is handled like any other report, through errata or a new RFC. Reviewers may be researchers, people well-versed in systems programming and future contributors.

# Document Format {#format}

## Source Format {#source-format}

A zuzu RFC is written in kramdown-rfc Markdown and built with xml2rfc into
plain text, HTML and PDF. The Markdown source is the authoritative version;
the built files are generated from it and are never edited by hand. Every
zuzu RFC MUST build without errors before it can leave Draft status.

## Front Matter {#front-matter}

Every zuzu RFC begins with a YAML header in two parts.

The first part holds the fields kramdown-rfc uses to build the document.
They are filled in as in this document:

title:
: The full title.

abbrev:
: A short title for the page headers.

docname:
: "zuzu-rfc-" followed by the four-digit number, for example
  "zuzu-rfc-0002".

category, submissiontype, ipr:
: Always "info", "independent" and "none". These keep the build tools from
  adding IETF text that does not apply to zuzu RFCs ({{ietf}}).

workgroup:
: Always "zuzu".

date:
: The year and month of the latest change.

author:
: One entry per author, with initials and surname (ins), full name (name),
  organisation (org) and email address (email).

normative, informative:
: The references cited in the text.

The second part is a "zuzu" block holding the RFC's place in the series.
The build tools ignore it; the RFC Editor's tooling and the published site
read it, and the published versions show its status and category at the
top.

number:
: The four-digit number ({{numbering}}).

category:
: standards-track, informational, process or experimental ({{categories}}).

status:
: The current status ({{statuses}}).

release:
: The zuzu release the RFC describes or targets, for example "Prowl 2.3".

created, updated:
: Dates of the first draft and of the latest status change.

updates, obsoletes:
: Numbers of earlier RFCs this one changes or replaces ({{updates}}), or
  empty.

superseded-by:
: The number of the RFC that obsoletes this one, once there is one.

review:
: "outside" or "self", recording how the RFC was reviewed before
  acceptance ({{role-reviewers}}).

## Required Sections {#required-sections}

Every zuzu RFC contains the sections its category requires:

| Section | Standards Track | Informational | Process | Experimental |
|---|---|---|---|---|
| Introduction | required | required | required | required |
| Conventions and Definitions | if it uses BCP 14 | if it uses BCP 14 | if it uses BCP 14 | if it uses BCP 14 |
| Specification (main body) | required | required | required | required |
| Rationale and Alternatives | required | recommended | required | required |
| Compatibility | required | if relevant | - | required |
| Security Considerations | required | required | required | required |
| Performance Considerations | required | if relevant | - | required |
| Verification | required | recommended | - | recommended |
| Registry Considerations | if it allocates | - | if it allocates | if it allocates |
| References | required | required | required | required |
{: title="Required sections by category"}

Introduction:
: What the RFC is about and why it is needed. Experimental RFCs also state
  their goal and exit criteria here ({{cat-exp}}).

Conventions and Definitions:
: The BCP 14 boilerplate, when the RFC uses its keywords, and definitions of
  terms a reader may not know.

Specification:
: The substance: the rules, behaviour or process the RFC defines or
  describes. Normative rules carry requirement identifiers
  ({{req-ids}}). Informational RFCs may end it with a "Known Issues"
  subsection.

Rationale and Alternatives:
: Why the design is the way it is, and which alternatives were rejected
  and why.

Compatibility:
: What changes for existing programs and for the ABI and what an older
  program sees.

Security Considerations:
: What an attacker could attempt against what the RFC defines, and why it
  fails, or what risk remains. "None" is allowed, with a reason.

Performance Considerations:
: The cost of what the RFC defines, with measurements where they exist,
  and whether each operation is bounded.

Verification:
: The tests, model-checked properties and other checks that show the
  implementation follows the RFC.

Registry Considerations:
: Any numbers the RFC allocates from a zuzu registry ({{registries}}).

References:
: Generated from the front matter.

## Requirement Identifiers {#req-ids}

Each normative rule in a Standards Track or Experimental RFC carries an
identifier of the form \[PREFIX-n\], so that tests, specifications and later
RFCs can cite it precisely.

- PREFIX is two to six uppercase letters chosen by the author, for example
  TASK or PORT. The RFC Editor records it in the prefix registry
  ({{registries}}); a prefix belongs to one RFC and is never reused.
- n is a decimal number starting at 1 and increasing in the order rules are
  written. A number is never reused within its RFC, also not after a rule
  is removed in a later draft.
- Each identifier appears once, at the start of its rule, written as a
  definition-list term:

~~~ markdown
\[TASK-7\]
: ManageTask(KILL, task, code) MUST fail with ERR_NOPERM unless the
  handle has CNTL.
~~~

An RFC that updates or obsoletes another gives its rules new identifiers
under its own prefix and lists which earlier identifiers each one
replaces. Process RFCs MAY use identifiers; Informational RFCs do not, since
they define no rules.

# Review and Publication {#review}

## Acceptance Checklist {#checklist}

Before moving an RFC out of Proposed ({{transitions}}), the RFC Editor
checks that it meets every applicable item:

1. It builds without errors, and its front matter is complete
   ({{front-matter}}).
2. It contains every section its category requires
   ({{required-sections}}).
3. The Introduction states the problem before the solution, and an
   Experimental RFC states its goal and exit criteria.
4. The Rationale explains the design and the alternatives rejected.
5. Every normative rule has a requirement identifier and can be checked by
   a test or a specification property, and the Verification section names
   them.
6. Security Considerations and, where required, Performance
   Considerations are written, not left empty.
7. It declares every accepted RFC it conflicts with as Updates or
   Obsoletes ({{updates}}).
8. Any numbers it allocates are listed in Registry Considerations
   ({{registries}}).
9. The review it needs has taken place ({{role-reviewers}}), and how it was
   reviewed is recorded in the front matter.

An item that does not apply to the RFC's category is skipped. An RFC that
fails an item goes back to its author, or to Draft if the problem is
substantial.

## Publication {#publication}

zuzu RFCs live in the zuzu-docs repository, one source file per RFC, named
by number and short title, for example "rfc/0002-prowl-tasks.md".

- Opening a draft: the author opens a pull request with the RFC in Draft
  status; the RFC Editor assigns the number in that pull request
  ({{numbering}}).
- Every status change is a commit to the RFC's source that updates the
  "zuzu" block ({{front-matter}}). Review comments are made on the pull
  request that moves the RFC to Proposed.
- An RFC is merged into the main branch once it leaves Draft, whatever its
  outcome; Rejected and Withdrawn RFCs are merged too, so the record is
  complete.

The RFC Editor publishes every merged RFC at zuzukernel.com/rfc/NNNN, where
NNNN is its number, in HTML, with the plain-text and PDF versions next to
it. The site also lists all RFCs with their number, title, category and
status. A published address never changes and never stops working; an RFC
that is Superseded, Rejected or Withdrawn stays at its address, marked
with its status and, where there is one, a link to the RFC that obsoletes
it.

## Archival {#archival}

Each release of zuzu-docs is archived with a Digital Object Identifier
(DOI), so that RFCs remain citable independent of the website. The RFC
Editor should make a release whenever an RFC becomes Final or Superseded, and the
archive service assigns that release its own DOI. A citation names the RFC
by number and title and gives the DOI of the release that contains the
cited version.

# Changes After Publication {#changes}

## Errata {#errata}

The text of a Final RFC never changes. An error found in it (a wrong value,
an ambiguous sentence, a broken reference) is reported to the RFC Editor,
who, if the report is valid, records it as an erratum: the date, the
section affected, the error and the correction. Errata are listed on the
RFC's published page ({{publication}}) and in zuzu-docs next to the RFC's
source. An erratum only corrects what the RFC was always meant to say; a
change in meaning requires a new RFC ({{updates}}).

## Updates and Obsoletes {#updates}

A new RFC changes an earlier one in one of two ways, declared in its front
matter ({{front-matter}}):

Updates:
: The new RFC changes or extends part of the earlier one. Both remain in
  force, and readers of the earlier RFC need the new one as well.

Obsoletes:
: The new RFC replaces the earlier one entirely. When the new RFC becomes
  Final, the earlier RFC becomes Superseded and its "superseded-by" field
  names the new one.

An RFC that updates or obsoletes another states, in its Introduction, what
changes and why.

## Relation to the Implementation {#implementation}

When the implementation and a Final RFC disagree, the RFC Editor decides
which one is wrong:

- If the implementation is wrong, it is a bug, fixed in the implementation;
  no RFC changes.
- If the RFC is wrong about what was intended, the correction is an
  erratum ({{errata}}).
- If the behaviour itself should change, a new RFC updates or obsoletes the
  existing one ({{updates}}), and the implementation follows once that RFC
  is Accepted.

The zuzu test suite is the conformance check: each requirement of a
Standards Track RFC is covered by at least one test named in its
Verification section.

# Rationale and Alternatives {#rationale}

Format:
: kramdown-rfc and xml2rfc ({{RFC7991}}) were chosen over plain Markdown
  for their proven document structure, the stable plain-text output, and
  mature tooling for references and cross-references. The source remains
  Markdown, so writing an RFC needs no special editor.

Numbering:
: Numbers are never reused, and they carry no meaning beyond order, so a
  citation stays valid forever and never becomes wrong when an RFC changes
  category or release.

Errata instead of edits:
: A Final RFC must mean the same thing to everyone who cited it. Editing
  its text would silently change what earlier citations refer to.

Informational RFCs for existing behaviour:
: Describing the current kernel (Prowl 2.3) as Informational RFCs records
  the baseline that later Standards Track RFCs change, without promising
  that the current behaviour will be kept.

Alternatives rejected:
: Issue trackers and wikis as the record of design, because neither gives
  stable numbers, statuses or a fixed text to cite. Free-form proposals as
  in {{PEP1}} and {{RUST-RFC}} were the model for the process itself, but
  a fixed format with required sections was preferred, so that every RFC
  answers the same questions.

# Security Considerations {#security}

The process itself has little effect on security. One rule matters: a
vulnerability found while writing or reviewing an RFC MUST be reported and
fixed before an RFC describing the vulnerable behaviour is published.

# Registry Considerations {#registries}

The RFC Editor keeps the following registries in zuzu-docs. A value is
added only by an RFC that allocates it in its own Registry Considerations
section, and a value is never reused.

- System-call numbers, including a range reserved for Experimental RFCs
  ({{cat-exp}}); the bounds of that range are set by the RFC that defines
  the system-call ABI.
- Error codes.
- Kernel object types.
- Rights bits.
- Requirement identifier prefixes ({{req-ids}}).

This document creates these registries and allocates no values in them.

--- back

# RFC Template {#template}

The template for new zuzu RFCs is the file "rfc/template.md" in zuzu-docs.
It contains the front matter of {{front-matter}} with placeholder values and
every section of {{required-sections}} as an empty heading. An author copies
it, deletes the sections their category does not require, and fills in the
rest. The template is not part of this document, so that it can be kept up
to date without a new RFC; it MUST NOT contradict this document.

# Acknowledgments {#acknowledgments}
{:numbered="false"}

The process borrows its format and much of its structure from the IETF
RFC series, and ideas from the Python PEP process {{PEP1}} and the Rust
RFC process {{RUST-RFC}}.
