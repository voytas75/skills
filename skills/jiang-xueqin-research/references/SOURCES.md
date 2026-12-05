# Source discovery and provenance

This reference provides starting points and classification guidance. It is not a closed source allowlist, and inclusion does not establish that a source is currently active, controlled by the author, complete, or accurate. Verify current ownership and publication provenance at the time of research.

## Starting points

| Candidate | Starting URL | Intended use | Required caution |
|---|---|---|---|
| Predictive History YouTube | https://www.youtube.com/@PredictiveHistory | Candidate author-associated video channel | Confirm that the channel is currently official or author-controlled; do not infer authenticity from its name alone. |
| Predictive History Substack | https://predictivehistory.substack.com/ | Candidate author-associated publication page | Verify authorship and publication metadata for each item. |
| Jiang.casa | https://jiang.casa/ | Discovery/index candidate | Treat as an independent index unless direct evidence establishes otherwise. Verify each item against its original publisher. |
| Predictive History Archive | https://predictivehistory.com/ | Archive/transcript discovery candidate | Treat as an independent archive, not an official author source. Check transcript against the original recording where possible. |

These are initial discovery candidates supplied for this research workflow. Their present availability, ownership, completeness, and accuracy must be checked during each relevant investigation.

## Search routes

Use whatever discovery capabilities the host environment makes available. Consider, where supported:

1. Author-controlled pages and channels.
2. Original interview host, publisher, or podcast episode page.
3. Publisher RSS or podcast feeds.
4. Full video/audio recordings and transcripts.
5. Search-engine results and public indexes.
6. Independent archives and transcript collections.
7. Credible secondary reporting that identifies an original appearance.

Do not assume every route is available in every environment. Record actual checks and failures.

## Provenance dimensions

Classify each item independently along these dimensions.

### Provenance type

- `ORIGINAL_AUTHOR`: published through a channel demonstrably controlled by the author.
- `ORIGINAL_HOST`: original publisher/host page for an interview or guest appearance.
- `REPOST`: a later copy of an existing item.
- `CLIP`: an excerpt from a larger appearance.
- `TRANSCRIPT`: written rendering of audio/video, with its producer identified.
- `ARCHIVE`: independently maintained archive or index.
- `COMMENTARY`: another party's discussion or summary.
- `UNKNOWN`: origin cannot be established.

### Evidence quality

- `HIGH`: original recording or publication directly inspected, with usable metadata.
- `MEDIUM`: reliable publisher record or transcript, but original content or some metadata is unavailable.
- `LOW`: indirect report, partial clip, weak metadata, or uncorroborated archive.
- `INSUFFICIENT`: cannot safely establish what was said or when.

Explain the reason for the classification. Do not use a numerical score unless the host environment requires one.

### Identity confidence

- `CONFIRMED`: the original source or reliable publisher identifies Jiang Xueqin as speaker/author.
- `PROBABLE`: credible but incomplete identification.
- `UNKNOWN`: attribution cannot be established.

### Content completeness

- `FULL`: complete publication or appearance is available.
- `PARTIAL`: clip, excerpt, selected transcript, or incomplete recording.
- `UNKNOWN`: completeness cannot be determined.

These dimensions must not be collapsed into one ranking. A primary source may have incomplete metadata; a secondary transcript may be useful without becoming primary evidence.

## Date handling

Record separately:
- `original_published_at`: first known publication date of the item;
- `appearance_recorded_at`: recording date, if independently known;
- `repost_published_at`: date of a later repost or re-release;
- `first_discovered_at`: when the agent first found the item;
- `last_verified_at`: last time the source and metadata were checked.

Preserve the publisher's displayed date and timezone where available. Do not substitute upload date for recording date. Do not treat a repost date as the original publication date. If the original date cannot be established, use an explicit unknown or bounded date and explain the basis.

## Deduplication

Use the environment's available state and memory mechanisms. Compare:
- canonical URL and redirects;
- platform-native item IDs;
- title, speaker, host, and publication date;
- recording/transcript content where available;
- whether the item is a clip, mirror, audio edition, or re-release of an existing appearance.

Do not rely only on title similarity or semantic similarity. Different interviews can discuss the same subject and remain distinct publications.

## Source expansion

Add a new source candidate to the research knowledge only when:
1. it has a clear discovery or corroboration purpose;
2. its operator/owner and relationship to the original material are described as far as known;
3. its limitations are recorded;
4. it is not misrepresented as official without evidence.

A new source candidate does not become an authoritative source merely because it was useful once. Reassess it when used.
