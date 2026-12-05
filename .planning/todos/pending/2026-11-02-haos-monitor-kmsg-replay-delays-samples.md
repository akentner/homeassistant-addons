---
created: 2026-11-02T00:00:00.000Z
title: HAOS Monitor - kernel ring buffer replay at start delays the samples (false stale incident)
area: haos-monitor
severity: minor
files:
  - haos-monitor/monitor.sh:85-101 (kmsg_filter, remote `cat /dev/kmsg`)
  - haos-monitor/monitor.sh:46-58 (log(), now(), rotate())
  - haos-monitor/monitor.sh:163-171 (ssh pipe into the line-by-line log loop)
---

## Problem

After every start of the add-on, HAOS Monitor shows one false `stale` INCIDENT for about 2 to 3 minutes
(`reasons=stale`, `age` rises past `problem_age`, then falls back to 0 on its own). Found 2026-11-02 while
switching the SSH key of host `ha-backup` (homelab-infra quick 261101-vxd); first suspected to be the key, it is not.

## Measured (log `/share/haos-monitor/ha_backup.log` on haos-op3050-1, start 2026-11-01T23:26:30Z)

- The login worked at once: `CONNECT`, `BOOT`, first `SAMPLE` within 1 s of `START`.
- No further `SAMPLE` line until 23:29:52Z (gap 201 s). `INCIDENT start` at 23:27:35Z (age=64), `INCIDENT end`
  at 23:29:57Z (duration 142 s). From 23:29:52Z about 21 `SAMPLE` lines arrive within 13 s, then the normal 10 s rhythm.
- The `up=` values in that burst rise by 10 s per line (up+10, +20, +31 ...): the remote sampler never stopped,
  only the writing of its lines to the log was late.
- In the gap there are 940 `KMSG` lines (about 4.7 lines/s). Their kernel timestamps (field 3 of the record, in
  microseconds) are 0 to 34 s after boot while the host had been up for 7.5 days, i.e. an old ring buffer replayed
  from its start.
- The two earlier starts of 2026-10-31 (19:05:07Z and 20:12:35Z, old key) each show exactly one INCIDENT in the following
  minutes too. So it happens on every start and has nothing to do with the SSH key. (The length of those gaps was not
  measured: BusyBox awk on the host has no `mktime`.)

## Analysis (read in the code, not tested)

- Remote side, `monitor.sh:101`: `( cat /dev/kmsg | kmsg_filter ) &` reads the whole ring buffer from the oldest record,
  no limit, and prints every record as `KMSG` (plus `KERR` for errors). It shares stdout, and so the single ssh stream,
  with the `SAMPLE` loop.
- Local side, `monitor.sh:165-170`: one `while IFS= read -r line; do log "$line"; done` consumes the stream. `log()`
  forks per line (`date` inside `now()`, `wc -c` inside `rotate()`) and appends to two files. That caps the rate at about
  5 lines/s, so about 940 replayed records take about 200 s.
- The stream is FIFO: `SAMPLE` lines sent during the replay wait behind it. `status.sh` computes `age` from the last
  `SAMPLE` line it sees in the log, so `age` passes `problem_age` (default 60) and the INCIDENT starts. When the backlog
  is through, the queued samples are written in a burst and `age` returns to 0.
- Side effect: every restart appends about 1000 old `KMSG` lines to a log that is already about 9.5 MB (116k lines).

## Options (not built, not tested)

1. Drop old records on the host (most effective). In `kmsg_filter`, pass on only records whose kernel timestamp is
   not older than `uptime at start minus a margin` (for example 60 s). It runs on the host with shell builtins, so it costs
   almost nothing and nothing old crosses the ssh pipe or the `log()` loop. Cost: kernel errors from shortly before the
   Monitor start are missing (the margin keeps most). Check that the HAOS host shell (BusyBox ash) can do the arithmetic
   on `${l#*,*,}`.
2. Replay only `KERR` records from the old buffer and `KMSG` from the start on. Smaller loss, but the host still reads
   and parses every old line.
3. Make `log()` cheap: no `date`/`wc` fork per line (batch the rotate check, take the time once per batch). Helps in
   general, does not bound the replay.
4. Raising `problem_age` hides the symptom and delays real alarms. Not recommended.

## Done when

- A restart of the add-on shows no `stale` INCIDENT in the first 10 minutes on a host with a long uptime
  (`ha-backup`, up about 7.5 days at the time of writing).
- The `SAMPLE` rhythm stays at `interval` seconds across the start (no burst).
- The existing add-on tests still pass; add a case with a fake `/dev/kmsg` that holds old records.

## Notes

- Not urgent: the INCIDENT is a false positive, but it can make Gatus ("Host Monitor (haos-monitor)", group "HA Backup")
  report briefly after each restart. Gatus history depends on group and name, so do not rename the endpoint.
- Related, homelab-infra: `.planning/quick/261101-vxd-plan-the-rebuild-dedicated-monitor-ssh-k/` (runbook C6 soak rule)
  and `.planning/TODO.md` follow-up item 11.
