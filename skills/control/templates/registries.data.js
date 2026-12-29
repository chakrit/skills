/*
 * Machine control's registries, which control.html shows under Registries. This file is
 * the only record of them: edit it, never a copy.
 *
 * The object assigned below, up to the closing "};", is strict JSON: double quotes, no
 * comments, no trailing commas. Every value is a string.
 *
 * orgs        {"org": "", "status": "", "github": ""}. org is the slug of the org
 *             folder's name; its control lives in ~/Documents/<org folder>/control.
 *             status is initiating (setup under way), initiated (you accepted the
 *             agent's report) or archive (no control agent). github lists the org's
 *             GitHub orgs, which can be named differently.
 * ports       {"range": "8000–8019", "owner": "", "granted": "YYYY-MM-DD"}, one block per
 *             row inside 8000–9000, en dash, no overlaps. The page computes free ranges.
 * heavyJobs   {"slot": "", "takes": "", "holder": ""}. holder is <org>:<project>, <org>
 *             while the slot is lent to an org the user gave priority, or none. Heavy
 *             jobs: full test suites, browser test runs, dependency installs, image
 *             builds, native compiles.
 */
window.REGISTRIES = {
  "orgs": [],
  "ports": [
    { "range": "8000–8019", "owner": "machine control", "granted": "{{date}}" }
  ],
  "heavyJobs": [
    { "slot": "big", "takes": "one large job: image build, full suite, compile", "holder": "none" },
    { "slot": "light", "takes": "cache-backed installs, lint, type checks only", "holder": "none" }
  ]
};
