# Model date added

The viewer's **Date added** sort uses the first main-branch git commit in which the primary model file appeared, normalized to UTC. This is not the filesystem time, export date, date of a later metadata edit, or a verified historical reference to a real-world object.

- The optional authoritative sidecar field is `date_added` (RFC 3339 UTC).
- The root and collection catalogs expose the same timestamp as `dateAdded`, so sorting does not fetch every sidecar.
- If a model has duplicate published sidecars or legacy mirrors, keep the earliest attributable date for their shared model ID.
- Keep the original timestamp on fixes and subsequent LOD updates. For a new independently browsable asset, derive the UTC timestamp from its first commit on main; update the sidecar and catalog together. Do not invent a date for a file whose history cannot be determined.
- The viewer defaults to newest-first when **Date added** is selected. Unknown timestamps sort after known timestamps in either direction.
