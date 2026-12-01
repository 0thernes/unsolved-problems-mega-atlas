# A23 - automated bot commits in history

The Build Standard v1.2.0 core item A23 ("Clean history and correct identity") reports
one failure in this repository:

    FAIL  A23  core  Clean history and correct identity
          placeholder, example or bot email in history

## What is actually in the history

50 commits. 48 of them are authored and committed by the owner, `0_0@0thernes.art`,
with no placeholder, example, localhost or invalid identity anywhere. The remaining **2**
commits are automated daily-registry synchronisations made by GitHub Actions:

    af0a850  chore(registries): daily sync 25 L...
    4688cf8  chore(sync): daily external registries...

both with the identity `41898282+github-actions[bot]@users.noreply.github.com`.
The standard's rule matches the fragment `@users.noreply.github.com.*bot`, so a machine
commit trips a rule written to catch *placeholder* identities.

## Why the history is not rewritten

Rewriting those two commits would change every commit hash after them and require a
force-push over a repository that other seats push to continuously. A bot commit is not a
forged identity, it is an accurate record of who ran the sync, so rewriting it would
*reduce* the honesty of the history in order to satisfy a keyword pattern. The audit is
report-only by design and the deviation is recorded here instead.

## What would remove it legitimately

Turning the daily-registry sync off, so that no further automated commit is created, and
letting the two existing ones age out of the release window. The sync scripts themselves
(`scripts/sync_external_registries.py`, `scripts/sync_lefttosolve.py`) remain available for
manual invocation, where the owner identity is used.

## Independent check

~~~bash
git log --format='%ae' | sort | uniq -c
git log --format='%h|%ae|%ce|%s' | grep -Ei 'example\.(com|org)|placeholder|localhost|invalid'
~~~
