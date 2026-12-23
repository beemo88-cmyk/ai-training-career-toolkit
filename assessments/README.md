# Original practice assessments
Attempt alone first; use the key afterward. These are not real employer tests.

1. Label “The order arrived two days early and the packaging was intact.” positive, neutral or negative.
2. Label “The package is scheduled for Tuesday.” using the same labels.
3. Prompt: “Name two uses of Python.” A: “Automation and data analysis.” B: “Python is only useful for websites.” Rank and explain.
4. A chatbot claims a source says X, but the supplied paragraph only supports Y. What should you flag?
5. A dataset repeats an ID with contradictory labels. What should your QA report do?
6. Two evaluators disagree on a borderline case. How do you improve the guideline without silently changing results?
7. A test set has labels leaked into the input features. Why is its performance misleading?
8. A customer record contains a phone number. How should you handle it in a public practice dataset?

## Answer key
1. Positive. 2. Neutral. 3. A; both uses are correct and two are specified. B is false and fails the count. 4. Unsupported claim and citation mismatch; cite the supplied evidence or abstain. 5. Flag duplicated IDs, explain inconsistency, preserve raw records and resolve through review. 6. Document the disagreement; clarify a rule and examples; independently re-test. 7. Data leakage inflates apparent generalisation. 8. Do not publish it; use synthetic or properly authorised de-identified data.
