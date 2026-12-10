---
name: delegate
description: Use subagents well - decide whether a job goes to one, bound it, run it and
  check its result. TRIGGER by default whenever a job could go to a subagent, including
  when the user asks for one (for example research while the conversation goes on), and
  before every subagent call, even when the user never mentions agents; also on "use
  agents", "get the agents to help you", "fan out" or "parallelize". DO NOT TRIGGER for
  a question answered from what is already in context.
---

# delegate

One operation: take a job from the decision to hand it off to its checked result. Run
steps 1 to 4 for every job that could go to a subagent.

1. **Decide.** If the user asked for an agent, the decision is made. Otherwise hand a
   job off only when the work as a whole finishes sooner that way: the job runs
   alongside other work, needs no result from work still running, writes nothing other
   work writes, and takes longer to do than to brief and check. Jobs that need a large
   context of their own, such as reading across many files, fit best. Do every other
   job yourself; if that is all of them, stop here.

2. **Bound the job strictly.** Write down, and nothing else:
   - the goal and what done looks like, at the size of the request;
   - the exact scope, what it must not touch, and that it adds nothing unasked;
   - every fact it needs from your context, including work already done (for example
     a replaced agent's transcript);
   - every governing rule, including each applicable correction or ruling the user gave
     in this conversation;
   - limits: a clock-time deadline ("stop by 14:30; check with `date`"), budgets for
     anything metered, and what to clean up;
   - what to return, and to stop and report anything it does not cover.

   Write it straight into the brief when it is short. When it is large, or several
   agents share it, write it to a plan file where the repository keeps work files; each
   brief is then to read that file and work within it, plus the job's own part.

3. **Run.** Run the agent in the background while you or the user go on with other work,
   and start independent agents together, as many as shared resources allow (for
   example machine load, a shared browser window, a rate limit).

4. **Check the result against its bounds.** Confirm the scope held and nothing was
   added; look at the work itself where you can, not only the report. Send a miss back,
   never pass it on as a recommendation. Judge whether it does what the request needs,
   not its polish.

## Done

Every job handed off came back and passed step 4. Evidence: each brief, any plan file,
and each checked result.
