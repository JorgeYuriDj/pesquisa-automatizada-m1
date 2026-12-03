# Auditing an agentic AI system for automated nuclear fusion research with a local LLM: what I fixed, what I reduced and what I measured

Author: Jorge Yuri, assisted by Claude and Codex.

Keywords: agentic AI, AI agents, automated research, AI scientist, AI for science, local LLM, open-weight model, nuclear fusion, fusion energy, research integrity, reproducibility, answer leakage, blinding, audit.

## Abstract

An agentic AI system, in which AI agents built on language models carry out a study, needs rules that block shortcuts. The expected answer must not reach the agents, the acceptance criteria must be fixed before the run, and every decision must be recorded. In this study, I check whether the first architecture of such a system could be fixed and reduced without losing those rules. The system was built for automated research in nuclear fusion and uses a local LLM, that is, a language model that runs on the project's own server. I also measure the cost of the process in time and in human interventions. The audit grouped the errors it found into nine themes and fixed the faults, nearly every one with a test that failed before and passed after. It also moved the code that executes a run, that is, a full execution of the research by the agents, into a separate and smaller copy. That copy completed a real run on December 2, 2026. The process was measured before and after the change of architecture, with the same measures. In the examined records, long pauses without a recorded reason disappeared, and this was the only process target met. The exchanges of messages between the AI assistants that carried out the audit were counted with different criteria before and after, so the numbers do not show a reduction. I still had to intervene often, and the reduced code stayed above the size target. It was also not possible to measure the process time without the waits for human actions. The scientific result of the run is not part of this text. The procedure was designed to deliver it only to me, as the person responsible for the project, so that it would reach neither the agents nor the assistants.

## Introduction

Automated research with AI agents promises a shorter path from a question to a verifiable result. That gain only counts if the process can be trusted, that is, if it preserves research integrity. When the same system chooses the method, runs the experiment and judges the answer, a small design error can turn an incomplete attempt into an apparent success, or let the reference answer leak to the agents that should find it. Recent studies of multi-agent systems describe failures of this kind, tied to the task specification, to misalignment between agents and to the verification of the result [1]. Other work shows that agent evaluations lose validity when the task or the answer check has gaps [2]. Systems like these belong to what recent literature calls agentic science, a phase of AI for science in which AI agents, sometimes called AI scientists, carry out research steps with autonomy [3].

The system audited here was built for nuclear fusion research and applies agents to a question on fusion energy taken from a physics study published by other authors. Its first architecture grew over several weeks of work and accumulated safeguards written at different moments. Before using it again, I asked for an audit with a practical goal: to learn whether the rules that protect the research really hold in the code, and whether the system could become smaller and faster without losing them. The audit was carried out with the help of AI assistants, under my direction: Claude coordinated the work, and Codex reviewed the changes. These assistants are not the agents that execute the research, and the rules also keep away from them the reference answer and the result of each run, that is, of each execution of the research by the agents.

The rules were fixed at the start of the audit, in a policy that I signed:
- the reference answer must not reach the agents;
- the acceptance criteria must be fixed before the run;
- a program, and not an agent, must decide whether an answer is accepted;
- the execution of the model must be captured from start to end;
- everything must be recorded and open to later audit;
- a rule may only change with my authorization, given in a signed decision.

## Methods

The audit followed a list of steps that only a program could mark as done, and only with the proof stored in the repository. Each step had a completion condition written before the work began. The proofs include the fingerprint of each file, a code computed from the content that changes when the file changes. For that reason, a proof changed afterwards stops being valid. The list closes each step only once, and a postponed step can only close with a new decision signed by me.

The search for errors combined automated tools with independent reviews by AI assistants from different companies. One of the rounds was blind: each assistant received only the code, without the project's context documents, so that the review would not be steered by the expectations of those who built the system. The findings were gathered in a single record, confirmed or refuted one by one, and closed in a list that I signed.

The fixes followed a criterion written beforehand. First, a test should fail while the error existed; after the fix, the same test should pass. This criterion had a known exception in the reduced copy, described in the results. In the first architecture, a second assistant attacked each fix with targeted mutations, that is, small changes to the code that the tests should detect. To be accepted, a fix had to make the attacks that used to break a rule stop breaking it.

The reduction moved the code that executes a run into a separate repository that only receives what the run uses. The copy follows a manifest, a list with the fingerprint of each copied file, and the copied code only runs after a review recorded by the reviewing assistant. On the server, the installation checks that the installed files are exactly those of the reviewed copy.

The real run used the reduced copy and a local LLM. The language model was Qwen3.5-9B, an open-weight model, that is, one whose parameters are published for anyone to download and use. The run used a quantized version, with those parameters stored in fewer bits to fit in less memory. The model ran on the project's own server, without depending on a commercial API. The procedure was designed so that the server screen showed only the progress and the final state, and so that the model's answer stayed in a folder that only the server administrator could read. At the end, I personally ran the comparison between the new answer and the answer of an earlier run, to learn whether the new run repeated the result of the earlier one. The receipts stored in the repository only say that the run was complete and that the comparison reached me.

To measure the process, the audit used the same measures before and after the change of architecture and declared the differences between the measurements. Before, the measurement window was the whole cycle of the first architecture up to the accepted run. After, the window ran from the signature of the first decision that authorized the new run to the delivery of the comparison to me. The measures come from repository metadata, such as the time of each recorded change, and from a deviation log written during the work. They count the exchanges of messages between the assistants, my interventions, the long pauses, of 30 minutes or more, the waiting times and the repeated reviews, that is, reviews done again on the same files. In the count of exchanges, the criterion changed. Before, the count added the messages between the assistants in both directions. After, it added only the requests that Claude sent to Codex and that received a reply.

## Results

The errors of the first architecture were grouped into nine themes. The high-severity ones included the risk of the reference answer reaching the agents, the risk of a rule changing without my signature, and the risk of a project secret, such as an access credential, going to the repository during an automatic save. There were also safety checks written with a Python statement that is skipped when the program runs in optimized mode. I approved the list and the priority of each theme.

In the reduced copy, the reduction policy listed eleven specific errors in the run code. For ten of them there is a test that failed before the fix and passes after it. The remaining error was in a part of the code that had no test. End-to-end tests, which run the whole flow, now cover it, but without a test that failed before the fix. Each project rule has its own mutation and test, which the official test round runs first. That round was approved by the non-regression criterion: each test had to end in the same state as in the reference round. The 349 tests ended in that expected state, and the 57 mutations listed in the project's table were detected. An expected state does not mean a passing test. Of the 349 tests, 332 passed, while 11 failures and 6 errors were already expected and repeated the state of the reference. The code and the tests did not change between that round and the real run.

The reduction fell short of the plan. The production code went from 16,666 lines in 37 files to 10,502 lines in 12 files, against a target of at most 4,100 lines and 10 files. The code actually loaded by a run went from 9,653 to 9,745 lines, far from the target of 3,380. I chose to keep the checks that protect the rules instead of cutting them to reach the number. The acceleration target was measured by counters of repeated operations, such as signature checks and computations of the fingerprint of the model file. It was met in an earlier measurement made with stand-ins for the real parts. That measurement does not capture real time and was not repeated on the copy that ran.

The real run did not finish on the first attempt. That attempt stopped before the run itself began, so it did not use up the signed authorization for the run. The reason was a file permission that was too strict, inherited from the program that launched the stages: the folder where the model would run was created locked, and the model's account could not enter it. The defect was in the launch program written by the audit, not in the research code. After the fix and a server restart, the second attempt went through the preparation stages and completed the run in 558 seconds. In the first architecture, the run that finished took 737 seconds. These are wall-clock times, counted up to the observation of the end, and they do not measure only the computation of the model. The server conditions were not the same either, so the difference does not measure a speed gain.

The measurement of the process compared the window before with the window after. In the first architecture, the window lasted 26.4 hours, and the intervals in which the model ran, measured on the wall clock, took 3.6% of that time. In the new architecture, the window lasted 47.6 hours, because it included the attempts that stopped before the run.

The exchanges between the assistants added up to 59 before and 29 after, counted with the different criteria described in the methods. For that reason these numbers do not show a reduction that can be credited to the architecture, and even the smaller count stayed above the target of 15. My interventions, counted with the categories of the first measurement, went from 16 to 18, against a target of 4. When the pasted terminal commands and the screenshots are added, the full inventory reaches 49 interventions. This inventory rests on reports written down during the work and on repository metadata, not on direct observation. Even without the entries deduced from those reports, the target was exceeded. Pauses of 30 minutes or more without a recorded reason went from 3 to 0 in the examined records, which do not include the changes recorded in the reduced copy's repository. This was the only process target met.

The process time without the waits for human actions could not be demonstrated. The long pauses of the new window add up to 32.9 hours, and the recorded reason of each one involves an action of mine, such as a signature, a paste or a screenshot. This sum, however, does not separate the short waits and includes a stretch in which the first attempt was in progress. For that reason the number is not a net process time, and the target of 4 hours remains undemonstrated. The repeated reviews also remained without a conclusion. The measurement found 4 candidate groups, but in each of them something besides the reviewed files had changed between one review and the next.

## Discussion

The new architecture stopped several times before completing the run, and these stops followed a pattern. Nearly every one of them happened the first time a part ran on the real server, after it had been tested only in a simulation. The simulation reproduced the flow of the stages, but not the permissions, the file owners or the state of the server's operating system. Each execution window, the period in which the server ran the prepared stages, stopped at the first of these details, and the next detail only showed up in the following window. Near the end of the audit, a read-only check of the real server looked for these details in a single pass, before the next window, and the next attempt of the run reached the end. With a single run, this sequence does not show that the check was the cause.

The measurement also shows where the process time goes. In the first architecture, the intervals in which the model ran took a small fraction of the window. In the new one, the recorded reason of each long pause involves an action of mine: signing a decision, pasting on the server a command prepared by the assistants or sending a screenshot. Removing lines of code does not change that waiting time. The hypothesis that follows from this measurement is that this time falls when the routine steps no longer depend on a person, as long as human oversight remains on the decisions that change rules, through my signature.

Checking each step had a visible cost. The rules required an independent review for each package of changes and a signature of mine for each decision outside the routine. I accepted that cost because it protects the research from shortcuts. For agentic AI systems in science, the next practical question is which checks can become an automatic rule, verified by a program, without going through a person.

## Limitations

The study rests on a single real run of the new architecture. A complete run shows that the path works on that day and on that server, but it does not measure a success rate.

The measurement windows before and after are not identical. The first began at the first record of the cycle, and the second began at the signature of the decision that authorized the run. The difference is declared, and the earlier numbers were not recalculated. The counting criterion for the exchanges also changed between the windows, so the count cannot measure a reduction.

Several measures depend on approximate times written down during my conversations with the assistants. The process time without waiting remains undemonstrated, and the repeated reviews remain without a conclusion for the whole window.

The reduction does not show that each remaining part is indispensable, because the audit did not remove parts to see a test fail without them. The rule that the reference answer does not reach the agents is part of the design and of the records, but the audit did not prove that it held over the whole history of the project. The test tied to that rule only detects a change in the folders that the isolated execution area shows to the model; it does not cover the other paths through which the answer could reach the agents.

This text does not report the scientific result of the run, nor whether it repeated that of an earlier run. The procedure delivered the comparison to me, and the audit receipts only record that it arrived, without what it showed.

## Conclusion

The first architecture of the automated nuclear fusion research system had faults that could weaken the research rules. The audit found and fixed the listed faults, nearly every one with tests that fail before and pass after. The reduced copy, with the local LLM, completed a real run, and the receipts of that run record only the final state and the delivery of the comparison to me, without the result. The process had no long pauses without a reason in the examined records, but it still depended on many actions of mine. A reduction in the exchanges between the assistants was not demonstrated, because the counting criterion changed, and the code did not reach the intended size. The next step is to turn the routine checks that today require a paste or a screenshot into automatic rules, and to measure again with the same yardstick.

## Declarations

**Use of artificial intelligence.** The audit, the texts and the programs were produced with the assistance of Claude (Anthropic) and Codex (OpenAI), under my direction and with my approval. I signed the decisions that change rules.

**Data and code.** The audit records, the measures and the programs that extract the numbers are in the project's private repository. I decide what can be shared with reviewers, and the material that the rules keep away from the agents, such as the reference answer, stays out of any sharing.

**Funding.** The work received no external funding.

**Competing interests.** I declare no competing interests.

## References

[1] Cemri, M. et al. Why Do Multi-Agent LLM Systems Fail? arXiv:2503.13657, 2025.
[2] Zhu, Y. et al. Establishing Best Practices for Building Rigorous Agentic Benchmarks. arXiv:2507.02825, 2025.
[3] Wei, J. et al. From AI for Science to Agentic Science: A Survey on Autonomous Scientific Discovery. arXiv:2508.14111, 2025.
