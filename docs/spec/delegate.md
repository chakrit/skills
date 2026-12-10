# delegate skill

Status: draft

The design of `skills/delegate/`, for agents editing that skill. Agents running the
skill never read this file; every rule they follow lives in its `SKILL.md`.

## What it is

The skill instructs agents to use subagents correctly in the first place: forward
compliance, not repair after the fact. It triggers on its own as the default mode whenever
a job could go to a subagent; it does not wait for the user to invoke `/delegate`.

## Rulings (chakrit, 2026-12-10)

- Delegate only where it actually finishes the work faster. Do not force delegation for
  its own sake: "don't just blindly use subagents unless it actually WILL make things
  finish faster. some tasks are faster to do serially".
- The skill auto-triggers often, as the default mode: "don't assume i'll `/delegate`
  first".
- Subagents do not have the primary agent's context.
- Corrections and rulings the user gives in the main thread do not reach a subagent.
- An agent left alone will always overbuild and go off the rails, so its work is bounded
  very strictly.
- Work that needs a big context is the ideal job to split to a subagent: "a big context
  work is exactly the ideal job to subagent-split".
- The skill also covers one-off agents: "it must also be usable for 1-off agents for
  example if i ask some agents to go research something while discussing other things".
- When there is big context, it is written to a plan file that subagents read and bind
  against, so a brief can be reduced to reading that file: "when there's big context,
  to have a plan file written down so subagents could read them and bind against them
  or the initial brief to it could be reduced to just reading that file".
- The skill holds rules for agents. Situation-specific content appears only as examples.
- Nothing is invented: the skill's content comes from chakrit's words.

## Earlier rulings the skill carries

From chakrit's design style run, 2026-11-23 and 24:

- Deadline: "either finish by the 30m mark or forget it".
- Budgets: "cap the magnific budget properly."
- Cleanup: "make sure chrome tabs are closed once agents are done w them ok?"
- Replacement agents: "have the subagents read previous conversation / don't repeat
  work".
- Concurrency on a shared resource: "you can run 2 chromes (or more, make judgements
  here)".
- No invention by agents: "i don't want any agent invention."
- Checking: "you failing to follow rules isn't an 'I recommend', it's an 'I'm sorry,
  let me fix this'" and "consider criticisms that are just nit or polish a waste of
  time now".

chakrit approved the skill text as it stood on 2026-12-10: "ok looks good now".

## Construction

`SKILL.md` is one operation in four steps: decide, bound, run, check. When the user asks
for an agent, such as research while the discussion goes on, the decision is the user's;
otherwise the agent decides by whether handing off finishes the work sooner. A job's
bounds go straight into the brief when short, or into a plan file the briefs point to
when large or shared. The rulings above are carried as imperatives inside the steps;
the reasons stay here.
