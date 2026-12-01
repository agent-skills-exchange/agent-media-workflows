# Project interfaces and acceptance

These are required project-supplied capabilities for the selected feature, not
bundled implementations or assumed host services. If one is missing, stop that
feature and report the gap. A host may use native document tools, a reproducible
PPTX builder or another supported renderer; record which actually ran.

| Interface | Required evidence |
| --- | --- |
| Brief and source | Audience, timing, constraints, master type and recovery location |
| Builder | Project-owned script/tool, version, input manifest and repeatable command |
| Assets | Authorised donor map, brand/identity sources, licences and originals |
| Renderer | Actual exported pages, fonts, dimensions and page numbers |
| Visual decision | Preview visible to the reviewer; explicit selection/correction |
| Cloud update | Qualified tool, account, exact IDs/revisions, concurrency check and recovery export |
| Sharing | Live resource/recipient/role/notification authority and returned permission receipt |
| Final export | Final ID/revision, notes check, viewable export and accepted master hash |

For a project with LibreOffice and Poppler already qualified, a typical local
render is:

```sh
soffice --headless --convert-to pdf --outdir build/qa assets/deck.pptx
pdftoppm -f 3 -l 3 -png build/qa/deck.pdf build/qa/slide-03
```

Run only in the authorised workspace. Renderer exit success is not a content,
font, clipping, notes or pixel review. Inspect the resulting named page before
presenting it. Use the actual host's visual-decision API, not an invented tool
name or a requirement to install a particular assistant's memory/MCQ service.

Keep one project publication manifest with account, master and exact alias
IDs. Confirm the current remote revision before mutation and reconcile a
concurrent edit instead of overwriting it. Preserve native exports first.
Name-based folder copying does not prove a stable ID or safe native overwrite.
After import, check each configured ID's returned type, revision/modification
receipt and viewable contents, including the present-from deck. Stop after a
locked version unless the user requests a revision.

Keep speaker notes and export acceptance separate. When the API is unavailable
or an export exceeds the provider's limit, reduce derivative image size without
damaging originals, use an already approved supported route, or report notes
as unverified. Do not infer cloud notes from local PPTX notes. No public image
hosting, credential extraction, API enablement or broader permission is implied.

Store durable decisions, private account/recipient mappings and accepted-master
records with the project, not in this skill. No talk, person's name, account or
private asset is a default for other installations.
