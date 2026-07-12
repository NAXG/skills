# Evaluation Rubric

Run every behavior case with the V2 Skill and with the baseline at commit `566730d`.

Grade each run on:

- trigger decision
- confirmed finding matches expected category
- no finding on safe control
- source, propagation or control, and sink evidence
- paths and line numbers verified from the fixture
- text-search or analyzer matches not admitted without review
- zero-result searches not used to justify N/A
- unresolved boundaries reported as limitations
- report excludes internal orchestration bookkeeping
- elapsed time, total tokens, and tool calls when the harness exposes them

The V2 acceptance target is full fixture correctness, no false N/A decisions, no lower recall than the baseline, and a median token reduction target of 20% without a regression greater than 10%.
