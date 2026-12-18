# Root-cause analysis

## Define the problem first
What exactly happened, where, when, how often, how big, and what is the gap from normal?
Collect data before theorising.

## 5 Whys
Ask "why?" repeatedly, but **verify each answer with evidence** before moving on. Branch when there
are several causes. Stop at a cause you can act on that would prevent recurrence. "Human error" is
never a root cause — ask why the system allowed the error (training, design, workload, checks).

## Fishbone (Ishikawa) diagram
Head = problem statement. Bones = categories, typically the 6Ms: Method, Machine, Material,
Man/People, Measurement, Mother Nature/Environment (adapt for services: policies, procedures,
people, place, systems). Brainstorm causes under each, then test the likely ones with data.

## Fault tree analysis
Top event at the top; causes below joined by AND gates (all needed) or OR gates (any one enough).
Used for safety-critical systems; quantifying probabilities needs reliability data and specialist
review.

## Verify and fix
- Confirm the cause: can you switch the problem on and off by changing it?
- Fix the cause, then check the result over time.
- Record the lesson and update procedures.
