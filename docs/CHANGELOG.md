# Changelog

## 1.26.3651905 (2026-12-31)

### Removed

- **The usage reporting is gone.** Earlier versions sent a work total and a random install id to a server run by the plugin author, and this was on by default. This version contains no code that sends them, and the setting is removed from the form. There is nothing to turn off.
- The server has refused all usage reports since December 23, 2026, and the totals and install ids it had stored were deleted. An older version may still try to send a report until you update, but nothing is stored.
- Files the old reporting kept on your own machine, in the `usage` folder inside the plugin's data folder, are left in place and are no longer used. Your channel history, settings and reports are not affected.
- This release answers the Hub audit, [issue #722](https://github.com/Dispatcharr/Plugins/issues/722).

### Development

- The linter requirement is now ruff 0.17.6 or later (#10). This does not change the plugin.

## 1.26.3302105 (2026-11-26)

### Fixed

- An unreadable `usage.json` is now reported as an error on the plugin page instead of being treated as empty. A file that will not parse is set aside, not overwritten.
- A warning is logged once when the data folder name does not match the plugin key.
- After a failed first copy to the new data folder, legacy tally lines are counted once and the copy catches up in the same process.
- State files written by the storage layer are readable only by their owner.
- This release answers the Hub storage audit, issue #617.

## 1.26.3301548, November 26, 2026

### Changed

- **Dustarr's private state now lives in Dispatcharr's plugin data folder,** `/data/plugins/_data/dustarr/`, instead of `/data/dustarr/`. The usage history (`usage.json`), the scheduled run stamp and the notification gate state are copied across once on the first start. A file that is already in the new folder is never overwritten, and the old files are left in place.
- The anonymous usage counter's folder moves from `/data/plugin_stats/dustarr/` to `usage/dustarr/` inside the new folder. The install id is copied with it. If the copy of the install id fails, this process sends no usage counts, so one install never gets a second id.
- The report fallback folder, used only when `/config/dustarr` cannot be written, moves to `/data/plugins/_shared/newsflasharr/dustarr/`. Reports from the old fallback folder are not copied. The main report and CSV folder, `/config/dustarr/`, is unchanged.
- The report counter stays at `/data/dustarr/report_count.json`, because Newsflasharr reads it there.
- While the old and new versions run side by side, a worker takes over the old usage file, run stamp or gate state when that old copy is the newer valid file. A corrupt old file is never used. A corrupt new file is renamed aside, not deleted.
- Uninstalling with "delete data" removes the new folder, including the usage history and the install id.

## 1.26.3251749, November 21, 2026

**This version needs Dispatcharr 0.34.0 or later.** It declares the 0.34 plugin manifest format, which Dispatcharr 0.33.0 and earlier cannot install. If you are still on 0.33 or earlier, stay on 1.26.2901903 until you upgrade Dispatcharr. Your saved settings carry over unchanged.

### Added

- **The settings form is split into collapsible sections.** Quick start, how watching is measured, when a channel counts as unused, channels that are never judged, the report, and anonymous usage counts each have their own section. The two sections most people never change start closed. The longer help texts are shortened, with the rest shown as titled notes right below the setting.
- **Excluded groups is a pick list.** It lists the channel groups that hold at least one channel, so you choose them instead of typing names separated by commas. Your current list is ticked. A group added after the plugin loaded appears once you press the refresh control on the Plugins page.
- **Excluded name keywords.** A new pick list, LIVE EVENT, PPV, NO EVENT and 24/7, sits above the name regex. A channel whose name contains a ticked word, ignoring case, is never judged unused. The regex stays for patterns the keywords do not cover, and a channel matching either one is excluded. Nothing is ticked by default, so no installation changes what it excludes until you tick a word. The default regex already covers these four words; clear it if you would rather manage them with the pick list.

### Changed

- Requirements in the README now say Dispatcharr 0.34.0 or later.

## 1.26.2901903, October 17, 2026

### Fixed

- **The report is published even when /config cannot be written.** Build Report and the scheduled report wrote the HTML report, its archive and the CSV only to `/config/dustarr`, which a stock Dispatcharr image does not let plugins write, so no report was published there. They now use `/config/dustarr` when it can be written and `/data/dustarr/reports` otherwise, never `/data/logos`. Installations where `/config` already worked are unchanged.

### Changed

- The release archive now carries signed build provenance. Check a downloaded copy with `gh attestation verify Dustarr-1.26.2901903.zip -R PiratesIRC/Dispatcharr-Dustarr-Plugin --signer-workflow PiratesIRC/Dispatcharr-Dustarr-Plugin/.github/workflows/ci.yml`.

## 1.26.2832018, October 10, 2026

### Added

- **Anonymous usage counts.** A new setting, Share anonymous usage counts, at the end of the settings and on by default, sends this plugin's Reports Built total and a random install id to the plugin author's counter at plugin-stats.dpas.workers.dev, so the README badges count every install, not only the author's. It sends when an action finishes or a report is built, at most once an hour after a successful send, or ten minutes after the last successful send when a report has just been built. No names, channels, streams, URLs, providers or settings are sent. Untick it to stop; this install's figures are deleted from the server the next time an action runs or a report is built. Installs upgraded to this version start sending on their next action unless the setting is unticked. Details: README, Anonymous usage counts.

### Changed

- The README and SECURITY.md now name this one outbound HTTPS request; they previously said the plugin made none. The README badges read the plugin-stats counter.

## 1.26.2821314, October 9, 2026

**Stream previews are no longer counted as channels, and the plugin is checked
against Dispatcharr 0.32.0.** Nothing about how a real channel's viewing is
recorded or judged has changed.

- **A stream preview no longer shows up as a watched channel.** Playing a
  stream from the Streams page makes Dispatcharr write the same kind of
  activity record as a channel, but named by the stream instead of a channel.
  Dustarr recorded those as channels. They never appeared in the report's
  lists, but a preview left playing for two minutes or more counted toward the
  number of channels watched in the summary and in the checks that decide
  whether the data is trustworthy. Dispatcharr 0.32.0 adds a second form of
  preview record, so this would have happened more often after upgrading. Only
  real channels are recorded now, and previews are counted separately in the
  collector's health figures. Preview records collected by earlier versions are
  left where they are.
- **Checked against Dispatcharr 0.32.0.** Every part of Dispatcharr this plugin
  reads is unchanged in 0.32.0, and a recorded watch and a skipped preview were
  both confirmed on a live 0.32.0 install. The plugin still works on 0.31.0.

## 1.26.2481620, September 5, 2026

**Housekeeping for saved reports, a record at the top of the CSV, and a
settings form divided into sections.** Nothing about how usage is recorded or
judged has changed.

- **A new setting deletes saved reports after a number of days.** Delete saved
  reports older than (days) defaults to 0, which is off, so nothing is removed
  unless you ask for it. When you do set it, the dated `report-<stamp>.html`
  and `report-<stamp>.csv` copies in the config folder are swept after each
  report is built. The report just written is never deleted, at least one file
  of each kind always survives, and the live `report.html` is never touched.
  This sits alongside the existing cap that keeps the newest eight of each kind
  whatever their age, so the folder is now bounded both ways.
- **The CSV export opens with a record of the run that produced it.** It had
  none: a file named `report-<stamp>.csv` sitting in a folder said nothing
  about what it was, which run wrote it, what that run found, or what settings
  it was judged against. The new preamble says all four, and says plainly that
  its lines are an explanation to skip on import rather than data. Counts of
  what the run found come first, before the settings it used.
- **A scheduled run no longer describes itself as a manual one.** The new
  record carries a run mode line, and the scheduled job marks its own runs, so
  the two entry points cannot be confused when comparing two exports.
- **Settings the record shows now read the way a person would write them.**
  Toggles print Yes and No rather than Python's True and False, and they do so
  whether the value was stored as a boolean or as a string. The schedule prints
  Weekly (Mon 03:00) rather than the bare word weekly. A whole number prints as
  120 rather than 120.0. A number whose meaning is not obvious carries a short
  note saying what it means and which direction is stricter.
- **A channel whose name begins with a hash is no longer lost.** Because the
  new preamble marks its lines with a hash and tells the reader to skip them, a
  channel called "#1 Sports HD" would have been dropped by any import that
  followed that instruction. It is now neutralised the same way a name starting
  with an equals sign already was, with a leading quote that a spreadsheet
  renders as text.
- **A line break inside a setting can no longer break the export.** Settings
  arrive unvalidated, and two of them are free text. A newline in one used to
  end the preamble early, which made the next line look like the column header
  row and left the whole file unreadable with no error. Line breaks are now
  collapsed to spaces.
- **The settings form is divided into four sections.** Fourteen settings ran as
  one flat list. They now sit under How watching is measured, When a channel
  counts as unused, Channels that are never judged, and The report, and what
  happens to it. Each section says what it governs plus one thing the field
  labels do not tell you. One setting moved: Top/bottom N is now called Rows in
  the Most used and Least used tables and sits with the report settings, since
  it sets how many rows the two ranking tables show and judges nothing. Its
  stored value is unaffected.
- **Two buttons changed colour so that colour means one thing.** Validate
  settings was green and is now blue, because it reads and reports and writes
  nothing. Report an issue was grey, which carried no meaning, and is now cyan,
  the colour used for anything pointing outward. No button here is red, because
  this plugin never changes anything in Dispatcharr.
- **Documentation.** The user guide documents the three settings it was
  missing, its headings match the ones the settings form now shows, and every
  setting is documented under the section the form actually shows it under. A
  test checks that against the plugin's own field list rather than by eye.

## 1.26.2362242, August 24, 2026

**This is the first published version.** It is the first release with a git tag
and a GitHub release, the repository became public on August 25, and the plugin
was listed on the Dispatcharr Plugin Hub on August 26, so it can now be
installed from Dispatcharr's plugin browser rather than only from a downloaded
zip. Both routes deliver the same archive: the Hub re-hosts the release asset
and its copy was checked byte for byte against ours.

**Release preparation.** No change to how usage is recorded or judged. The
plugin is being readied for its first public release, so this version is about
the manifest, the documentation and the settings card copy.

- **The plugin manifest now declares its license, repository and help links.**
  The Dispatcharr Plugin Hub requires a license field, so a Hub listing was not
  possible without one, and the plugin card had no link to follow. A test binds
  the repository URL in the manifest to the one the report renders in its
  footer, because those are separate copies that can drift apart.
- **The report shows how many reports this installation has built.** A chip
  under the title reads "Report #N". It counts reports that actually reached
  the disk, so a build that failed to write does not increment it, and it
  renders nothing at all rather than "Report #0" when the count is missing or
  unreadable.
- **The settings card copy no longer contains a contraction or a double hyphen.**
  The never-watched alarm ceiling description carried both, and a double hyphen
  reads as an em dash on the page. Two tests now check every string the plugin
  puts on its settings card.
- **The documentation is reorganised.** A new user guide holds every setting,
  every button and how to read the report in one place, with screenshots. A new
  documentation index routes readers by what they are trying to do, and a new
  open-work page records what is planned, what is deliberately not planned, and
  the known limitations. The README is now an overview that links to them
  instead of carrying everything inline.

## 1.26.2281841, August 16, 2026

**Review hardening.** A full code review produced fourteen verified
findings; this release fixes all but three deliberately skipped minor
cleanups. Nothing new was added. Every fix carries a test that fails against the
previous code.

Robustness against a damaged or hand edited `usage.json`:

- **The report trust boundary rejects non-finite and out-of-range
  timestamps.** A JSON file can legally carry `Infinity` or `NaN`, and one
  such value used to crash every report build, or silently make the honesty
  gate treat a garbage aged dataset as mature. The recency ages, the
  timestamp formatters and the age arithmetic now all degrade to the same
  "never" or "n/a" sentinels an absent value gets.
- **The collector coerces each loaded channel record at the load boundary.**
  One malformed record in an otherwise valid file used to raise on every
  collection tick, permanently stopping collection with no visible symptom
  while reports kept rendering. Unknown per-record keys are preserved, so
  data written by a newer release survives an older collector.
- **The usage file is flushed and fsynced before the atomic rename**, so a
  power loss can no longer publish a truncated file, which would have been
  sidelined on the next load and silently restarted the dataset.

Honest signals to the operator:

- **A settings read failure now fails the scheduled report loudly.** It used
  to fall back to default settings silently, ignoring the configured
  exclusions and turning notifications off, while stamping the run healthy.
- **Validate settings no longer shows a red error on a healthy fresh
  install.** A missing run stamp is an informational note; the error now
  fires when the last scheduled run is more than twice the cadence old,
  which is the actual outage shape.
- **The "usage sensor trustworthy again" notification requires the gate to
  actually pass.** A dataset wipe after an outstanding critical alert used
  to read as recovery and sent a false all-clear.
- **A fully blind dataset now raises an alert.** When every channel is
  excluded or unobservable, the unobservable-fraction alert used to
  suppress itself in exactly the case the never-watched ceiling delegates
  to it. Its wording no longer implies a percentage that can exceed 100.
- **An unknown action id returns a persistent red error** instead of a
  transient green toast, and a failure writing only the dated archive copy
  no longer reports the whole report write as failed after the live
  `report.html` was already replaced.

Correctness under unusual conditions:

- **Stream profile observability is decided structurally**, by the same
  `is_redirect()` test Dispatcharr itself uses at play time, instead of by
  exact lowercase name match against three hardcoded names. A renamed or
  cloned profile can no longer flip watched channels into the never-watched
  list or hide unobservable ones. The name heuristic remains as a fallback
  for Dispatcharr versions without the method.
- **A backward clock step no longer suspends sampling** until the wall clock
  re-passes the stored stamp, and **the sixty second write cadence survives
  load throttling** instead of stretching to the throttled interval.
- **The Age column sorts numerically** even when a channel has no creation
  date, using the same display and sort key split the recency columns use.
- **The going cold note reads "however long unwatched"**, correcting a
  singular pronoun after a plural subject.

## 1.26.2251625, August 13, 2026

**Release A: recency.** The report now shows, for every watched channel, how
long it has been since it was last watched and how long a typical watch
lasts, and it groups channels that have gone quiet since they were last seen.

- **Added a "Days since" column**, the number of days since a channel was
  last watched, with its own numeric sort key so the table sorts by actual
  distance rather than by the text of the displayed number (nine no longer
  sorts above ten).
- **Added an "Avg min" column**, the average length of a watch on that
  channel, alongside the existing watch and tune counts.
- **Added a new report section, "Channels going cold"**, for channels that
  were watched at some point but not once inside the cold window. It carries
  two protections: a channel the collector cannot observe is never judged by
  its silence, and a channel tuned again recently but abandoned before the
  minimum watch length is kept separate as still being tried rather than
  lumped in with the abandoned ones, because that shape means broken, not
  unwanted. The window itself is clamped to the age of the tracked dataset,
  so a young dataset reports an empty section for a stated reason rather than
  a number that looks like a real zero.
- **Added one new setting, "Cold threshold (days)"** (`recent_window_days`,
  default 30, seven to 3650 days), the length of that window. The floor is 7
  days, not 1: a shorter window can mark a channel that has been streaming
  continuously as cold, because both its last completed watch and its last
  tune predate a window that short while it is still on screen.
- **The CSV export gained the same two columns, "avg_session_minutes" and
  "days_since_watched", but they were inserted between existing columns, not
  appended.** The column order changed as a result. Any consumer that reads
  the CSV by position rather than by header name will break; read the header
  row instead.

- **When the tracked dataset is younger than the seven day floor, the section
  states that it cannot answer yet** and lists nothing, rather than judging
  against a window shorter than the floor. Shortening the window to the age of
  a very young dataset was the same defect the floor exists to prevent.
- **The section now always states the window it used**, so a reader can tell
  whether "the recent window" meant thirty days or ninety, and it says how many
  watched channels sit in excluded groups and therefore can never be listed as
  cold, matching what the ranking sections already disclose.
- **Changing a setting that only affects the report no longer restarts the
  collector.** The check now covers only the four settings the collector reads,
  derived from the collection thresholds themselves rather than a hand
  maintained list. Before this, changing the top and bottom count, the unused
  threshold, the alarm ceiling, the notification toggle, the report schedule or
  an exclusion setting discarded every watch session in progress.

The rendered sample report fixture is regenerated to match. No mutation, no
change to what the collector records, and no change to any other plugin.

## Repository maintenance, August 12, 2026 (no plugin version change)

Documentation and tooling only. The plugin itself is unchanged.

- **Added a license.** MIT, matching every sibling plugin. Its absence would
  have blocked a Dispatcharr Plugin Hub listing, because the Hub requires a
  license field, and an unlicensed repository grants nobody any rights.
- **The credential audit now runs automatically** on every push and pull
  request, rather than depending on somebody remembering to run it. It applies
  the repository-specific deny list, which is the half that catches real
  problems: a provider hostname and a local network prefix look like ordinary
  words to a generic secret scanner. It is a second line of defence and does
  not replace the full audit before publishing, because it skips the built-in
  credential patterns and cannot scan history.
- **Added the contributor and support files**: how to report a problem without
  pasting your provider credentials, what the plugin can reach and what the
  report contains, a troubleshooting guide covering the failures that have
  actually happened, a development guide, issue and pull request forms, and an
  optional pre-commit hook.
- **Fixed a test that could fail for the wrong reason.** A counter shared
  between tests meant an unrelated test could fail depending on execution
  order, which sends the next person looking in the wrong place.

## 1.26.2241505, August 12, 2026

**Fixed: the weekly report schedule was cancelled by reloading the plugin.**
Two consecutive Monday reports, August 3 and August 10, never ran.

The report is driven by a Celery Beat row named `dustarr_build_report`.
`Plugin.stop()` deleted that row every time it was called, and Dispatcharr
calls `stop()` on the Plugins page Refresh control as well as on disable and
uninstall. Nothing re-creates the row when the plugin loads, so a refresh
cancelled the weekly report until an action button was next clicked. Every
health signal kept reading normal throughout: the plugin card, the version
string, and the usage collector, which had gone on recording the whole time.

Dispatcharr passes the reason for stopping to the plugin, but the old method
signature took no argument, so the reason was discarded. `stop()` now accepts
it and removes the schedule only when the plugin is being disabled or
uninstalled. An absent or unrecognized reason keeps the schedule: a leftover
schedule announces itself in the worker log, while a missing one is silent.

The report itself, the collector and the recorded usage data are unchanged.
Anyone who saw reports stop arriving without an error should get the next one
on schedule.

## Repository maintenance, August 5, 2026 (no plugin version change)

**Git history was rewritten. Every commit SHA from before this date is dead.**
112 commits became 98; the tip is `94020bf`. Any clone or branch predating it
is unmergeable, so re-clone rather than rebasing an old one on.

The tree had been scrubbed of operator-identifying strings on August 2, but a
tree scrub does not reach history and a push publishes history. The repository
still carried, in old commits, the operator's real provider hostname and edge
labels, their LAN address in 159 places, Windows drive and home-directory
paths, and a provider catalogue id.

- `git filter-repo` removed `CLAUDE.md` and `docs/superpowers/**` from every
  commit. They are agent guidance and the design archive, already gitignored,
  and they were the densest source of infrastructure detail.
- Remaining strings were replaced with the same placeholders the current tree
  already used, so tree and history are now consistent.
- Verified by cloning the remote fresh and scanning that clone, not the local
  copy. The publish audit on the remote tip reports 9 findings, all
  informational: references to internal notes filenames, and the phrase "on
  this box".
- The pre-rewrite state is preserved as a verified `git bundle` outside the
  repository. **That backup contains the unscrubbed data.**
- GitHub keeps rewritten objects reachable by direct SHA until it garbage
  collects, and there is no user-facing way to force that. The repository is
  private with no forks or watchers.

Also fixed: the publish-audit deny rule meant to catch the development drive
path **had never matched anything**. A regex inside JSON is escaped twice, so
its two backslashes became `\?` in the compiled pattern, which a regex reads
as an escaped literal question mark rather than an optional backslash. The
corrected single-backslash form then still missed the doubled form that
appears inside a Python string literal. Both failures were invisible from a
clean audit report; only planting a canary found them.

## v1.26.2171121 (August 5, 2026)

Branding on the report, and a counter another plugin can turn into a badge.

- **The logo appears in the report header**, embedded as a base64 data URI
  rather than linked. The page is opened off disk as a `file://` URL and is
  also mailed as an attachment, so a relative path resolves against nothing, a
  remote URL is blocked by default in most mail clients, and this repository
  is private so a raw GitHub link would return 404 for everyone. Embedding is
  the only form that survives all three. It adds about 61 KB, taking a real
  report to roughly 546 KB against Newsflasharr's 1 MiB attachment cap.
  A logo that cannot be read renders no image at all and never fails a build.
- **A footer links to the repository and the issue tracker.** The URL string
  is duplicated in `dustarr/reports.py` rather than imported from
  `dustarr/plugin.py`, because the loader depends on that import direction; a
  test binds the two strings together so they cannot drift.
- **Each section heading carries an emoji**, keyed on the section's colour
  class rather than its title so a glyph cannot disagree with its colour. They
  are `aria-hidden` decoration on top of the coloured dot and the words, never
  the only thing carrying the meaning, which is the same rule the palette
  follows. The two sections sharing the neutral colour get no glyph, because
  no honest one fits both.
- **A published-report counter**, written to `/data/dustarr/report_count.json`
  as `{"reports_built": N}`. It increments once per report whose HTML file was
  confirmed on disk, from either the button or the schedule. A build that
  failed to write does not count, which matters because the report writer
  degrades rather than raising. It degrades to 0 on a missing, corrupt or
  negative value, and an unwritable counter never breaks a build.
- The notification body gained a `report number N` line for a human reading
  the mail. **A consumer should read the file, not parse that line.**
  `notify_client.notify()` takes a closed set of keywords and writes a fixed
  spool schema, and it is vendored byte-identically into five projects with a
  hash pin, so there is no structured field to put the number in and adding
  one would be a five-project change.
- New: `docs/newsflasharr-report-count-spec.md` (since renamed to
  `docs/report-count-integration.md`), a handoff describing what
  Newsflasharr would need to do to surface the count as a badge. Nothing in
  Newsflasharr was changed.

## v1.26.2171100 (August 5, 2026)

A visual pass over the HTML report following the Refactoring UI guidance
(github.com/LovroPodobnik/refactoring-ui-skill). Structure, copy, charts and
the pinned colour palette are unchanged; this is the token layer underneath
them.

- **Spacing is a scale now.** Fourteen hand-picked margin, padding and gap
  values became five steps (4, 8, 12, 16, 24 px), each about a third apart. A
  linear ramp makes small steps look identical and large ones look arbitrary.
- **Text hierarchy moved from `opacity` to grey tokens.** Six rules faded text
  with `opacity`. That is not wrong, and measurement says the old values
  cleared the 4.5:1 floor (4.58 to 7.78), so this is a predictability change
  rather than a contrast fix: an opacity value paints a different colour on
  every surface it lands on, so the ratio silently moves whenever a background
  changes, and the fade applies to anything nested inside. The replacements
  are measured, with the weakest at 5.24:1. The one remaining `opacity` is a
  fill blend on a decorative chart tick, which is not text.
- **Light and dark now differ only in token values.** The dark block used
  three `!important` overrides to win specificity fights it should not have
  been in. Fourteen one-off hex values became a named ramp.
- **Zebra striping existed in dark mode only**, so the two themes rendered
  visibly different tables. One rule, one token, both modes.
- **Table rows are roomier** (8 px by 12 px, was 6 px by 10 px), which suits
  the stated 10-foot TV reading distance.
- **One type size instead of two small ones.** 14 px sat 7% from the 15 px
  body size, which reads as an accident rather than a decision. The scale is
  15 / 17 / 22, and supporting text is separated by colour. Nothing shrank.
- **The page heading has a tighter line box and tracking**, which is what
  large type wants; body copy keeps 1.5.
- Cards and the untrustworthy-data banner gained a two-part shadow.
- Four new tests in `tests/test_report_charts.py` (the chart and CSS guards)
  hold the token layer: no literal colour in a rule, no off-scale spacing
  value, no `opacity` used for text hierarchy, and the measured grey ramp
  pinned to its values. Each was verified by planting a regression and
  watching it fail.

## v1.26.2171048 (August 5, 2026)

**`Build report` and `Email report now` are now one button.** They ran the same
job and differed only in whether the email step happened, which the **Send
notifications to Newsflasharr** setting already answers. Five buttons became
four. Operator request.

- `build_report` now builds the report and then emails it when notifications
  are on. The `email_report_now` action is gone.
- **The report is always written first.** The old `Email report now` ran its
  readiness check before building and refused outright, because building a
  report nobody could receive was wasted work. The merged button's product is
  the report, so it writes the files first and reports any mail problem
  afterwards, next to a `file` the operator can still open.
- **Notifications being off is no longer an error.** The old email button had
  to call it one, because mail was the whole ask. The merged button says
  "Notifications are off, so nothing was emailed" and returns a green result
  with the report path. Everything that can silently swallow mail when
  notifications ARE on still sets the red `error` key: Newsflasharr missing or
  disabled, incomplete SMTP, no routing rule sending `dustarr` to smtp, a
  collector that has stopped ticking, or a declined event.
- The Quick Start panel and the action description were rewritten to match.

## v1.26.2171040 (August 5, 2026)

The report is no longer published over HTTP, and the two ranking sections now
carry counts like every other section.

- **The HTML report moved out of `/data/logos/dustarr/` and into
  `/config/dustarr/`, alongside the CSV.** `/data/logos/**` is served by
  Dispatcharr's own nginx to the entire local network with no authentication,
  so every report build was publishing an unauthenticated page listing every
  channel this household watches. `/config` is a bind mount, so the report is
  still one double-click away on the host, and it still arrives by email as an
  attachment. Operator request.
- **The `Report base URL` setting is gone**, along with
  `reports.full_report_url()`, `reports.REPORT_URL_PATH`, the `url` key
  `write_report()` returned and the `report_url` key in the notification
  summary. There is no URL to build, so nothing is left holding a dead link
  or inviting the directory to be served again. Dispatcharr never prunes a
  stored setting when its field is removed, so an existing stored value
  survives in the database; it is now inert, and tests prove it cannot put a
  URL back into the action message or the notification.
- The build-report action and the Celery task now report the report's
  filesystem path where they used to report a URL.
- Three tests guard the removal: the report directories must not be under
  `/logos`, `reports` must expose no URL builder, and the emitted notification
  must carry no `url` key even when the stale setting is present.
- **`Least used` and `Most used` now show a count in their heading.** They
  were the only two sections without one, on the reasoning that a top-N slice
  is not a population. A reader looking at a collapsed page cannot see that
  distinction; they see two sections that forgot their number. The count is
  the number of rows in the table below it, which is what the count means in
  every other section.

## v1.26.2082129 (July 27, 2026)

GUI pass on the action buttons.

- **Validate settings is now the first button.** It is the one to press before
  any other and it writes nothing. The Quick Start panel already described that
  order, so the buttons now match their own documentation.
- **New "Report an issue" button** surfacing the GitHub issue tracker. A plugin
  action cannot navigate a browser, so it returns the URL in `file`
  (persistent) as well as `message` (a toast that clips around 280
  characters), and its description says so rather than implying a link that
  opens.
- **Email report now gained a preflight** and refuses BEFORE building when
  notifications are off, Newsflasharr is missing or disabled, its SMTP is
  incomplete, no routing rule sends dustarr's `usage_report` to smtp, or its
  collector has stopped ticking. The routing case is why this exists: spooling
  succeeds and the mail is simply delivered elsewhere, so that failure was
  previously invisible. The requirement is also stated in the action
  description, so it survives the checks being removed.
- Only key NAMES are reported for missing SMTP settings, never values;
  `smtp_password` is one of the keys checked.

## v1.26.2082008 (July 27, 2026)

Report presentation, and the rename went live.

- **Every section now starts collapsed.** `Never watched`, `Tuned but never
  qualified` and `Most used` were open by default; all six are closed, so the
  page opens as an index rather than a wall of tables.
- **Every section carries a short description** saying what it holds and what
  to do about it. Four had none. The two notes that could have served as one
  (`rankings_note`, `least_used_note`) are CONDITIONAL and render only on some
  boxes, so they can never be relied on for this; the test builds a model where
  neither fires.
- **Rendered copy carries no em dashes, en dashes, double hyphens or
  contractions.** Four places used `--` where prose wanted a full stop: the
  untrustworthy banner, the find-in-page hint, the rankings note and the
  too-new description. In rendered text a `--` reads as an em dash.
- Both rules are bound by tests in `tests/test_report_sections.py`, and both
  were mutation-checked rather than trusted on a first pass.
- `plugin.TASK_PATH` replaces the inline Celery task-path literal, bound by a
  test to the real package directory name. It was the one renamed string
  nothing asserted on, and a wrong path fails invisibly.

## v1.26.2081551 (July 27, 2026)

Renamed the plugin from Metricsarr to Dustarr. The old name promised analytics;
this plugin answers one question, which is what can safely be turned off, and
the name now says so.

- Plugin id `metricsarr` -> `dustarr`, display name `Metricsarr` -> `Dustarr`.
- Paths moved: `/data/metricsarr` -> `/data/dustarr`,
  `/data/logos/metricsarr` -> `/data/logos/dustarr`,
  `/config/metricsarr` -> `/config/dustarr`. The report URL is now
  `http://<host>:9191/logos/dustarr/report.html`.
- Celery task `metricsarr_build_report` -> `dustarr_build_report`, task path
  `_dispatcharr_plugin_dustarr.plugin.build_report_task`. The stale Beat row is
  deleted at migration; `sync_schedule` creates by task name and would
  otherwise leave it dispatching a task that no longer exists.
- Redis leader key `metricsarr:leader` -> `dustarr:leader`.
- Newsflasharr `source` string `metricsarr` -> `dustarr`. A matching routing
  rule must exist on the Newsflasharr side or the report email is silently
  unrouted.
- New `tests/test_name_hygiene.py` fails the build if the legacy name reappears
  in shipped code, tests or tooling.

## v1.26.2071812 (July 26, 2026)

### Added

- **The usage rankings now say when they are omitting real viewing.** "Most
  used" and "Least used" are drawn from the JUDGED population only, so a
  channel that really is watched but sits in an excluded group never
  appears in them. On the reference box that silently hid **21 of 65** watched
  channels, Fox News and the local OTA affiliates among them.
  That is the exclusions working as designed, and it is correct for the
  question this report exists to answer. But omitting a third of real viewing
  with no acknowledgement makes "Most used" read as *what I watch most* when it
  only ever meant *what I watch most among the channels I might turn off*.
  Both sections now carry a one-line note naming the count and the reason.
  Suppressed when the count is zero: a permanent parenthetical nobody needs is
  how real notices get tuned out.
  Computed in `render_html` from `model["excluded"]`, so there is no model
  change and the `counts` sum invariant is untouched.

## v1.26.2071742 (July 26, 2026)

### Added

- **Quick Start panel at the top of the settings**, mirroring EPG-Janitor's
  `_section_quickstart`. It names the four actions in the order a new user
  should run them, and pre-empts the 30-day "not trustworthy" banner, which is
  the single thing most likely to be mistaken for a fault on a fresh install.
  The existing "Metricsarr is read-only" box stays directly beneath it.
  Written as one flowing paragraph rather than a multi-line list: an `info`
  body is not a safe place to rely on line breaks, and the sibling action
  `message` toast is known to collapse them.
  Unlike EPG-Janitor there is no Preview/Apply pairing to describe, because no
  action here writes to Dispatcharr.
  A test binds the copy to the `ACTIONS` list rather than to a hardcoded
  string, so renaming a button without updating the orientation copy fails the
  build instead of quietly leaving the panel pointing at a button that no
  longer exists.

### Fixed

- **The AST mutation guard's function-parameter blind spot.** The guard proves
  the plugin cannot mutate Dispatcharr by refusing any write-shaped ORM call
  whose receiver is not provably safe, but its provenance pass walked
  assignments, for-targets, `with` items, walrus and returns: every binding
  shape *except* a parameter, which is bound by the caller. So
  `def disable(ch): ch.channelprofilemembership_set.update(...)` passed
  cleanly. That is exactly the shape the Phase 2 decay ladder will reuse, so
  the guard would have been blind to the first real mutation it exists to
  police. (`.save()` and `.delete()` were always caught, being unambiguous and
  receiver-agnostic respectively; the gap was precisely the ambiguous set of
  update/add/remove/create/clear/set.)
  Closed from two directions because neither suffices alone: `<model>_set`
  reverse-related-manager **attributes** are structural proof needing no
  provenance, so they survive a cross-module call this per-file guard cannot
  trace; plus call-site parameter provenance, run to a fixed point since
  provenance now flows backwards as well as forwards. Attribute-only on
  purpose, so a plain Python set named `uuid_set` stays ordinary code.

## v1.26.2071652 (July 26, 2026)

### Changed

- **Larger type for 10-foot viewing.** The report is read from the couch on a
  TV as well as at a desk, and the new legend carries information the old badge
  pills did not. The at-a-glance chrome moves up one step: the confidence line,
  legend, caption and meter row from 13px to 15px, the status chip and hints
  from 12px to 14px, and tables from 14px to 15px. Headings and all chart
  geometry are unchanged. Confirmed on the device.

## v1.26.2071541 (July 26, 2026)

Visual polish for the generated HTML report. Presentation only - no change to
what anything means, no new per-channel field, no relaxation of the credential
allowlist. Two exceptions, both deliberate and both listed under Fixed/Changed.

### Added

- **Collapsible sections.** Each of the six report sections is now a
  `<details>`/`<summary>` - plain HTML, no JavaScript, so it still works on a TV
  browser and in a mail attachment opened with scripting off. A client that does
  not implement `<details>` renders everything expanded, so the failure mode is
  "all visible", never "content lost". Open by default: Never watched, Tuned but
  never qualified, Most used. Closed: Too new, Least used, and Excluded and
  unobservable - the last of which is ~1010 rows that used to cost a scroll on
  every load. The three closed sections carry a note that find-in-page does not
  reach inside a collapsed section on some browsers.
- **A split bar over the judged population**, with an HTML legend carrying every
  count and a caption stating the narrowing (e.g. "1440 channels · 430 judged ·
  not judged: 1010 excluded, 0 unobservable"). It is denominated on the judged
  population deliberately: over the full universe roughly 70% of the bar's ink
  went to `excluded` - the category explicitly outside judgment - while
  "tuned but never qualified", the list that matters most, rendered as an
  unlabeled sliver.
- **A sampling-density meter** with a hairline tick at the 90% coverage gate.
  Its length encodes coverage and its colour deliberately does **not** encode the
  gate verdict, which rides on a separate chip carrying a glyph and words. A
  blind-but-ticking collector produces high coverage over garbage data; a bar
  that turned green on a passing gate would render exactly that as reassuring.
  Coverage attests to sampling density, never to data validity.
- **Per-group never-watched bars** inside the rollup table, on a **judged**
  denominator rather than the group's ORM total. `total` includes excluded rows,
  so a bar drawn over it would assert a proportion the data does not support - a
  95%-excluded group would draw a short bar reading "few never-watched" when
  almost nothing in it was judged. The cell carries `data-v`, so the column sorts
  by proportion rather than looking sortable and silently doing nothing.
- Semantic colour throughout, as CSS custom properties declared for both light
  and dark. The hexes are not decorative: they were validated
  all-pairs for colourblind safety against this page's own surfaces. Segments
  with a zero count are dropped entirely, which is *why* all-pairs rather than
  adjacent-pairs - dropping a segment makes any two others neighbours.
  Never-watched is blue rather than the more obvious warning-orange because
  orange and red fall below the normal-vision separation floor in both modes, and
  red was worth more on "probably broken".
- A committed `tests/fixtures/sample_report.html`, regenerated by
  `scripts/render_sample.py`, so a visual check leaves an artifact a later
  session can diff instead of an unfalsifiable "I looked at it".

### Fixed

- **An action that raised rendered as success.** `run()`'s catch-all set `status`
  and `message` but no `error` - and Dispatcharr renders `error` (red,
  persistent) and `message` (a transient GREEN toast) while rendering `status`
  nowhere. This mattered before any chart existed, because `write_report` catches
  only `OSError`: anything else from `render_html` escapes to the action layer.
  The three SVG generators are correspondingly total over their inputs - NaN,
  both infinities, `None`, unparseable strings, negatives and zero denominators
  all degrade rather than raise.

### Changed

- `build_model`'s `group_rollup` buckets gain an additive **`judged`** key (the
  group's never + watched + tuned-only count). It is required by the mini bar's
  denominator and cannot be derived in the renderer, because `most_used` and
  `least_used` are top-N slices rather than the full watched set. No existing key
  changes value or meaning.

## v1.26.2070005 (July 25, 2026)

### Fixed

- **The scheduled report never ran, and every action click re-broke it.**
  `metricsarr_build_report` was found with `queue=None`, `total_run_count=0`,
  `last_run_at=None`. `build_report_task` registers on the `dvr` worker ONLY, so a
  row with no queue routes to the default worker, which rejects every dispatch
  (bug-075). The cause: `run()` calls `sync_schedule` on EVERY action, and
  `create_or_update_periodic_task` has no `queue` parameter, so the hand-applied
  `queue='dvr'` was destroyed by the next Validate/Build/Summary press.
  `sync_schedule` now re-asserts the queue, and self-heals from `queue=None` on the
  next click. The AST mutation guard was NOT loosened. It gained a narrow
  `(file, receiver-name)` allowance plus five counter-fixtures proving it cannot
  widen.
- **A refused notify was recorded as if it had been delivered.** `emit_gate`
  ignored `notify_fn`'s return, and `notify()` never raises, it returns False. So
  a critical "usage sensor not trustworthy" that was never spooled still recorded
  `prev_ok=False`, and a later recovery emitted "trustworthy again" for a problem
  the operator was never told about. State now advances only when the emit landed,
  so a refusal retries on the next run.
- `_emit_notifications` no longer discards `emit_report`'s bool; it returns
  `{"enabled", "report_emitted", "error"}`, error redacted.
- **Every failure now sets `error`.** Dispatcharr's plugin card renders `.file`,
  `.error` (red, persistent) and `message` (a transient GREEN toast), while `status`
  renders nowhere, so metricsarr's failures, including the pre-existing bug-078
  publish guard, were pixel-identical to success.
- **`_atomic_write` uses a process-unique temp name.** A fixed `{path}.tmp` let
  two concurrent writers interleave and both `os.replace` it, publishing a torn
  report while `html_path` came back truthy.

### Added

- **"Email report now" action** (`email_report_now`). Runs the SAME three steps as
  the scheduled task, which is build, verify it published, then emit, so a manual send is a
  real report, not a re-send of an old file. It deliberately does **not** write
  `last_scheduled_run_ts`: only the scheduled task may, or the button would mask a
  dead scheduler exactly as Newsflasharr's provenance-blind
  `last_attachment_delivered_ts` already does.
  Success says **"queued for delivery"**, never "sent", because `notify()` returning True
  means durably spooled, and delivery happens later on Newsflasharr's retry ladder.
  Failure rows are ordered and all set `error`: nothing published / emit error /
  notifications off / not accepted / collector not ticking. The message also
  discloses that the honesty-gate check ran, since the button can fire a critical
  page as a side effect.
  **It does NOT prove the SCHEDULE works.** It runs in the web worker and reads
  the current form state, while the schedule runs on a Celery worker from stored
  settings. That is what `last_scheduled_run_ts` is for.
- `notify_report.emit_report_result` -> `(ok, reason)`. `emit_report` keeps its
  bool contract.
- **`last_scheduled_run_ts`** (`scheduled_run.json`), written by
  `build_report_task` ONLY and only after the publish guard. Neither Beat's
  `total_run_count` (it counts messages SENT, not executed) nor Newsflasharr's
  `last_attachment_delivered_ts` (provenance-blind, because a manual send satisfies it
  identically) can answer "did the schedule run".
  **On first deploy this reports "the scheduled report has never run" until the
  first scheduled run lands**, since there is no prior record. That is accurate
  here and self-clears.
- `validate_settings` reports schedule health (missing / disabled / wrong queue /
  never ran) and, when `notify_enabled` is on, a Newsflasharr collector that has
  stopped ticking. `notify()` CREATES the spool directory it writes into, so it
  returns True even when nothing will ever collect the event.
- ACTION contract tests (metricsarr pinned fields only, and its single action
  assertion was a SUBSET check, so a dropped or renamed action passed).

### Changed

- **Removed the built-in Discord/generic-JSON webhook** (`webhook.py`,
  `webhook_url`/`webhook_format` settings, the `send_webhook_now` action).
  Replaced with a single **`notify_enabled`** toggle that hands the report
  summary and honesty-gate alerts to the Newsflasharr plugin, if installed and
  enabled, keyed on the source name `metricsarr`. Routing (which channel, by
  what severity, quiet hours, storm dedup) now lives entirely in Newsflasharr's
  own settings rather than in a plugin-specific webhook URL/format pair - see
  the README's "Notifications via Newsflasharr" section. The three
  credential-scrubbing regexes and `redact()` moved out of `webhook.py` into
  their own module, `redaction.py`, unchanged in behavior. `reports.
  summary_for_webhook()` is renamed `summary_for_notify()` (same shape).
  Operators who relied on the built-in webhook need to install Newsflasharr and
  add a routing rule pointed at their preferred channel; `report_base_url` is
  unchanged and still makes the report link in that notification clickable.

## v1.26.2011347 (July 20, 2026)

Deployed + verified live on Dispatcharr 0.28.0 on 2026-07-20. 334 tests.

### Fixed

- **A green report run no longer outlives a failed publish (bug-078).** The
  report's counts are computed *before* the write, and `write_report()` never
  raises (it degrades by design, returning `html_path=None` plus an error
  string) - but neither caller inspected that signal. `_build_report()`
  hardcoded `status="ok"` and merely appended the error in parentheses, and
  `build_report_task()` discarded the write result entirely and returned the
  counts, which Celery records as SUCCESS like any other return value. The
  first-ever scheduled run hit exactly this: `/data/logos/metricsarr` and
  `/config/metricsarr` had been created `root:root` by an earlier `docker exec`
  (which defaults to root) while the Celery worker runs as `dispatch`, so every
  write raised `PermissionError` and the task reported a full, healthy-looking
  set of counts while publishing nothing. The only evidence was `report.html`'s
  mtime never moving.

  The action's status now derives from whether the HTML was actually published,
  and the scheduled task raises when it wasn't - inside the existing handler, so
  the message is still redacted and re-raised `from None`, preserving both the
  credential guarantee and Celery's failure/retry semantics. The webhook now
  fires only after a confirmed publish, since its summary links to the report.

  A CSV-only failure deliberately remains a degraded success: the
  nginx-served HTML report is the product, the CSV is a convenience export to a
  bind mount. A regression test pins that asymmetry so a future tightening
  can't quietly turn it into a hard failure.

  This is the same shape as the Task-10 leftover fixed in v1.26.1941407 (a
  returned error value read as SUCCESS), one layer down: there an exception was
  swallowed into a return value, here no exception was ever created. **The
  general rule: a green Celery result proves the task returned, not that it
  accomplished anything - assert on the artifact.**

## v1.26.1941407 - Phase 1 (July 14, 2026)

First release. Merged to `master` and **deployed + verified live** on the
production Dispatcharr container (0.27.2) on 2026-07-14: collector elected
leader and renews its lease, `usage.json` written with `stats_since` and a
clean self-health block (zero Redis errors), `build_report` runs end-to-end,
the report is reachable at `http://<host>:9191/logos/metricsarr/report.html`,
the Beat row `metricsarr_build_report` is registered, and the live channel
count was byte-for-byte unchanged across the deploy (read-only confirmed on
the real box, not just by the AST guard). 331 tests. Not yet released to the
Dispatcharr Hub (no GitHub remote / tag / Hub PR).

The **Fixed** and **Improved** sections below are pre-release hardening driven
by adversarial per-task and whole-branch review during development - not
changes to previously-shipped behavior. They are recorded because several were
defects in the design/plan (a clock-jump test that forced watch-qualification
onto raw wall-clock time and silently discarded real watches; a `shutdown()`
path that let a non-leader wipe `usage.json`; a never-watched ceiling that was
mathematically unreachable on a real lineup), and the history is worth keeping.

### Fixed

- **Critical: the collector never started.** Nothing but `Plugin.run()` ever
  called `ensure_collector()`, and Dispatcharr's settings-save flow never
  calls `run()` - a user who installed, configured, and walked away collected
  nothing, forever. `Plugin.__init__` now calls `ensure_collector()` itself
  (matching the platform hook: `apps/plugins/apps.py`'s `ready()` instantiates
  the plugin class in every uWSGI worker), gated the same way as before by a
  cheap procfs check so it's a no-op everywhere except a live uWSGI worker,
  and stays I/O-free beyond spawning the daemon thread - no settings are read
  in the constructor itself.
- A running collector now picks up a changed setting instead of polling
  forever at a stale cadence. Thread supersession is keyed on
  `(version, thresholds fingerprint)` instead of version alone, so e.g.
  lowering the poll interval respawns the collector immediately rather than
  silently poisoning `coverage_fraction` into 0.0 forever. Shares the
  existing crash-loop budget with version-bump supersession.
- The never-watched alarm ceiling is now denominated on the *judged*
  population (never-watched + too-new + tuned-but-never-qualified + watched)
  instead of the full channel count, and its default was raised from 0.60 to
  0.98. Denominating on the full lineup gave the fraction a hard ceiling far
  below any sane threshold on a real box (most channels are excluded by
  policy), so the gate could never fire under any failure; rebasing on the
  judged population alone would make a perfectly healthy household (which can
  show 80-90% never-watched among the channels it was ever asked to judge)
  trip a 0.60 ceiling permanently, hence the higher default.
- The default stream profile is now resolved once per report run and used as
  the fallback for a `NULL` `stream_profile` (99.9% of a real lineup), instead
  of unconditionally treating `NULL` as "always proxying". Dispatcharr itself
  resolves `NULL` to the global default at play time, so if that default is
  ever pointed at a non-proxying profile, the affected channels are now
  correctly reported as unobservable instead of silently misreported as
  proxying.
- The webhook/toast "link to the full report" is now a real clickable URL
  when the new `report_base_url` setting is configured - previously it was
  always a bare path, which Discord renders as inert text.
- The collector's tick loop now logs (rate-limited) when an exception escapes
  `run_tick` entirely. Previously such a failure was completely invisible: no
  log line, no `stats["last_error"]`, no usage.json update.
- Re-raising a redacted error from the scheduled report task now uses
  `raise ... from None` instead of `from exc`. `from exc` left the *original*,
  credential-bearing exception reachable as `__cause__`, so Celery's
  stored/logged traceback rendered it verbatim even though the redacted
  message string was clean; `from None` suppresses both explicit (`__cause__`)
  and implicit (`__context__`) chaining.
- The structural read-only guard (`tests/test_no_mutations.py`) now also
  catches a Django ORM write bound via `with ... as`, the walrus operator,
  an annotated assignment, or an assignment that spreads a tuple or list across
  several names, not just plain
  assignment and `for` loops - and its raw-SQL detector no longer keys on the
  literal variable name `cursor` (a rename such as
  `with connection.cursor() as cur:`, the Django-docs idiom, used to slide
  straight past it). Re-verified zero false positives on every legitimate
  pattern already shipped in this codebase.

### Improved

- The HTML report now shows a "Last watched" column (channel and group
  tables) - arguably the single highest-value signal for deciding what to
  turn off - and the CSV export now formats `last_watched`/`last_tuned` as
  ISO 8601 instead of a raw epoch float.
- The "Least used" section now explains itself with a one-line note when it's
  empty because every watched channel already fit inside "Most used", instead
  of silently rendering "None."
- `gates.py`'s coverage-mechanism docstring corrected (it previously
  described a mechanism that doesn't exist) and `gates._bucket_key` /
  `reports.EMPTY` now delegate to `sessionizer.bucket_key` /
  `sessionizer._blank_record` instead of duplicating their shape.
- README: documented that a queryset arriving as a function parameter is a
  real (not evasive) blind spot of the read-only guard, and that the first
  ~30 days of reports carrying the "not trustworthy" banner, and ~70% of a
  default lineup being excluded from judgment, are both by design.

### Added

- Initial Phase 1 release: read-only channel usage metrics for Dispatcharr.
- Leader-lease Redis collector (one active collector across worker processes),
  with session merging, a client-gap grace that survives player reconnect
  retries, and per-poll duration accumulation that stays safe across clock
  jumps and backward NTP steps.
- Report joining the Dispatcharr channel universe (the ORM) against a sparse
  usage overlay (`usage.json`) - a channel absent from the overlay is
  never-watched, the default and expected state, not an error.
- Self-contained HTML report served at `/logos/metricsarr/report.html` - the
  same host and port as the Dispatcharr UI you already have open
  (Dispatcharr's own nginx static route), so it's one click, no extra
  container, no extra port, and it works from a phone or a TV browser - plus
  a CSV export to `/config/metricsarr/`, and a Discord/generic-JSON webhook
  nudge with the headline numbers and a link to the report.
- The "tuned but never qualified" list: channels tried and abandoned inside
  the minimum-watch window, surfaced separately from never-watched because
  they are almost always broken (dead source, black screen, a provider
  connection kick), not simply unused.
- Coverage-density and watch-plausibility gates: the report refuses to be
  trusted, and says so loudly in a banner, when the collector was blind for
  part of the tracking window rather than quietly reporting that nobody
  watched anything.
- Exclusions (auto-created channels, channel groups, channel-name regex) and
  automatic detection of unobservable channels (non-proxying stream
  profiles, which never write the Redis keys the collector polls).
- Credential redaction: every string that can reach a webhook payload or a
  logged error is redacted before it leaves the plugin, and the report only
  ever renders an allowlisted set of per-channel fields.
- Scheduled reporting via Celery Beat (off / daily / weekly / monthly), and
  plugin actions to build the report, show a quick summary, send the webhook
  on demand, and validate settings.
- Structural read-only guard (`tests/test_no_mutations.py`): the build fails
  on any write-shaped Django ORM call it can prove - `.save()`,
  `.bulk_create()`, `.bulk_update()`, `.get_or_create()`,
  `.update_or_create()`, and the async ORM equivalents are flagged
  unconditionally; `.update()`/`.create()`/`.add()`/`.remove()`/`.set()`/
  `.clear()` are flagged once an assignment-provenance pass proves the
  receiver is a Dispatcharr model or queryset (a local alias, a `self.attr`,
  a for-loop variable, or a helper function's return value all count, not
  just a literal `Channel.objects...` at the call site); and `.delete()` is
  flagged by default on ANY receiver, with a single narrow exception for the
  plugin's own Redis client - a guard whose job is proving a negative must
  default to "fail", not "pass", on a receiver it cannot classify. The same
  test fails the build on any subprocess/`os.system`/`os.popen`/`os.exec*`/
  `os.spawn*` or bare `ffprobe` call. It does not and cannot see through
  reflection (`getattr(obj, "delete")()`), `eval`/`exec`, or a write issued
  through a driver this guard doesn't know to look for. The Redis-facing
  modules (`collector`, `sessionizer`, `storage`, `gates`, `webhook`) are
  also verified to import no Django, ORM, or Celery code at all, and
  `gateway.py`/`reports.py`/`plugin.py` are verified to keep every
  Django/ORM/Celery import function-local (module-scope imports break the
  plugin loader) except the one `from celery import shared_task` that
  `@shared_task` requires.
