# Manual playlist verification checklist

Automated tools cannot reliably read YouTube playlist contents (titles,
video IDs, exact ordering) because the page renders that list client-side.
To avoid inventing metadata, `resources/krish-naik-playlist.yaml` currently
uses topic-level links marked `needs-manual-check` for everything except
the one video whose title/URL was given directly (playlist position 1).

Do this once, ideally in Week 12-13 before Phase 3 starts:

- [ ] Open the playlist: https://www.youtube.com/playlist?list=PLTDARY42LDV7WGmlzZtY-w9pemyPrKNUZ
- [ ] For each topic row in `resources/krish-naik-playlist.yaml`, find the
      matching video and fill in:
  - [ ] `title` — exact video title as shown
  - [ ] `url` — the specific `watch?v=...` URL (not just the playlist URL)
  - [ ] `position` — its position number in the playlist
- [ ] Change that entry's `verification_status` from `needs-manual-check` to
      `verified`, and set `access_date` to today.
- [ ] If the playlist's actual order differs meaningfully from the topic
      order assumed in `curriculum.yaml` (Weeks 13-24), open a short note
      in `progress/dashboard.md` or a GitHub Issue — the weeks can be
      reordered without changing dependencies, since Phase 3's internal
      order is a design choice, not a hard requirement.
- [ ] Commit the updated YAML: `git commit -am "Verify Krish Naik playlist metadata"`

This checklist is intentionally small — it's a one-time, five-minute pass,
not a blocker for starting Week 1.
