# Project Blueprint and Activity Evidence Working Notes

> This file is a working guide. The team must carry out, review and understand each activity, and replace placeholders with its actual workshop evidence, screenshots and agreed contributions. Do not claim that a workshop or team task happened unless it did.

## Project title
Personal Expense and Budget Analyzer

## Problem statement
Students and other individuals may find it difficult to keep a consistent record of money received and money spent, understand where their expenses go, and check whether their spending is within a monthly budget. This project provides a simple terminal-based Python program to record income and expenses, classify expenses, store records in CSV files, and analyse monthly spending against overall and category-wise budgets.

## Intended users
Students and individuals who want a simple offline record of their personal income and expenses.

## Objectives
1. Record income and expenses with dates and descriptions.
2. Classify expenses using a fixed set of categories.
3. Store and retrieve records using CSV files.
4. Calculate monthly income, expenditure, balance and category totals.
5. Compare actual spending with overall and category-wise budgets and display rule-based warnings.

## Scope
Included: local single-user records, income and expense entry, transaction listing and deletion, CSV persistence, monthly summaries, category analysis, overall/category budgets, budget warnings.
Not included in this version: bank account integration, cloud synchronization, multiple user accounts, machine learning, automatic bank transaction import or a graphical interface.

## Main modules / functions
| Sub-problem | Function(s) | Responsibility |
|---|---|---|
| Prepare storage | `initialize_files`, `read_records`, `write_records` | Create and access CSV files |
| Validate inputs | `get_valid_amount`, `get_valid_date`, `get_valid_month`, `choose_category` | Reject invalid user entries |
| Record money received | `add_income` | Save an income record |
| Record spending | `add_expense` | Save an expense record |
| Inspect / correct records | `display_transactions`, `delete_transaction` | View and remove transactions |
| Budget setup | `set_budget` | Save overall or category budget |
| Monthly calculations | `get_month_transactions`, `monthly_summary` | Calculate totals and net balance |
| Spending interpretation | `category_analysis`, `check_budgets` | Find category shares, highest category and budget status |
| User interaction | `show_menu`, `main` | Menu navigation and program control |

## Activity 3: Problem Decomposition Workshop
### Decomposition
The team should write each sub-problem on a separate card or sticky note, then group cards into storage, input validation, transaction management, budgeting, analysis and interface modules.
### Function mapping
Use the table in “Main modules / functions” above.
### Evidence to add
- Photograph or screenshot of the team's actual decomposition cards/board: [INSERT]
- Short note: who participated, when it happened, and any changes made after discussion: [INSERT]
- Explain why each sub-problem can be developed and tested separately.

## Activity 4: Card Sorting Activity
### Suggested card groups
- User input cards: transaction type, amount, date, description/source, category, month, budget limit.
- Processing cards: validate amount/date, calculate totals, group by category, calculate percentage, compare against budget.
- Output cards: saved confirmation, transaction list, monthly summary, category table, budget warning.
- Storage cards: expenses CSV, income CSV, budgets CSV.
### Alternative approaches to compare
| Design question | Alternative A | Alternative B | Project choice and reason |
|---|---|---|---|
| Persistent storage | Plain text file | CSV file | CSV: rows and named columns suit transaction records and can be opened in spreadsheet software |
| Data organization | One list of mixed records | Separate income and expense files | Separate CSV files: simpler fields and easier beginner-level processing |
| Program structure | One long block | Small functions | Small functions: easier to read, test and explain |
| Budget design | Overall budget only | Overall and category budgets | Both: allows a total limit and more detailed category checks |
### Evidence to add
- Photograph of the actual sorted cards: [INSERT]
- Team's discussion and final justification: [INSERT]

## Activity 5: Decision Tree Design
### Main menu decision logic
Start -> display menu -> read choice -> check choice:
1 add income; 2 add expense; 3 view transactions; 4 delete transaction; 5 set budget; 6 monthly summary; 7 category analysis; 8 check budget; 9 exit; otherwise show invalid choice -> return to menu.
### Input validation logic
Read amount -> can it be converted to a number? If no, ask again. If yes, is it greater than zero? If no, ask again. If yes, accept it.
### Budget decision logic
Calculate spent / budget * 100 -> if spending is greater than budget, show exceeded alert; otherwise if percentage is at least 80%, show warning; otherwise show within-budget message.
### Flowchart evidence
Create and insert a clear flowchart for (a) menu navigation and (b) budget decision: [INSERT DIAGRAMS]
The flowchart must match the final submitted code.

## Activity 6: Object Modeling with Paper Cards
This project is implemented with functions and dictionaries rather than custom Python classes. For the required paper-card modeling exercise, the team can model the real-world entities conceptually without claiming that each is a Python class.
| Conceptual entity card | Attributes | Behaviours / operations in the program |
|---|---|---|
| Expense | id, date, description, category, amount | Add, display, delete, include in analysis |
| Income | id, date, source, amount | Add, display, delete, include in monthly totals |
| Budget | month, category, limit | Set/update, compare with spending |
| Expense category | category name | Group and total expense records |
| Monthly summary | month, total income, total expenses, net balance | Calculate and display summary |
### Relationships
- A month can have many expense records and many income records.
- A month can have one overall budget and multiple category budgets.
- Each expense belongs to one category.
- The program uses functions to operate on dictionary records read from CSV.
### Encapsulation and inheritance discussion
The current program does not implement Python classes, so it does not implement class-based encapsulation or inheritance. In the paper-card model, discuss how keeping each record's data together in one conceptual entity helps organize information. Do not claim inheritance is implemented. If the faculty rubric explicitly requires a working inheritance example, ask the faculty whether conceptual modeling is sufficient before adding object-oriented code, because the agreed project level is basic Python.
### Evidence to add
- Photograph of actual entity/object paper cards and relationship drawing: [INSERT]
- Team explanation of why no class inheritance is used in the current implementation: [INSERT]

## Activity 7: Data Interpretation Challenge
Use a clearly labelled sample dataset, or anonymized real test data approved by the team. Do not present invented sample values as actual user spending.
### Suggested sample data for a demonstration
For a test month, enter several expenses across at least three categories, at least one income record, one overall budget and two category budgets.
### Interpret
- Total income, total expenses and net balance.
- Category-wise totals and percentage shares.
- Highest-spending category.
- Overall budget utilization and any overrun.
- Category budgets that are nearing or exceeding their limits.
### Evidence to add
- Screenshot of actual program output using the team's entered test data: [INSERT]
- Summary table containing the actual values from that run: [INSERT]
- Optional bar chart made from the same values: [INSERT]
- Two or three insights based on the actual output: [INSERT]

## Testing plan
| Test | Input | Expected result | Actual result / evidence |
|---|---|---|---|
| Normal expense | Positive amount, valid category and date | Expense saved to CSV | Fill after running |
| Invalid amount | Text or zero/negative amount | Reject and ask again | Fill after running |
| Invalid date | Incorrect date format | Reject and ask again | Fill after running |
| Monthly summary | Several income and expense records in one month | Correct totals and balance | Fill after running |
| Budget boundary | Spending at 80% of limit | Warning displayed | Fill after running |
| Budget exceeded | Spending above limit | Exceeded alert and amount shown | Fill after running |
| No records | Analyse a month with no expenses | Helpful no-data message | Fill after running |
| Persistence | Close and reopen program | Previously saved CSV records remain | Fill after running |

## Team contribution record
The proposed division must be confirmed by the team and updated to reflect actual work:
- Arpit Kumar: menu and integration/testing (proposed)
- Akash Maurya: income and expense functions (proposed)
- Paras: CSV storage and transaction handling (proposed)
- Chiransh Mehra: budget and analysis functions (proposed)

Record actual contributions and evidence; all members should understand the complete program.

## Challenges and learning
Complete this section after development. Record real problems encountered, how the team resolved them, and what each member learned.

## Conclusion and future improvements
Write after the program is tested. Possible future improvements (not implemented in this version): graphical interface, exportable monthly report, recurring transactions, multiple user profiles or visual charts.

## References / acknowledgements
List the Python documentation, course materials, tutorials and AI assistance actually consulted. Follow faculty rules for acknowledging AI-assisted learning and code development.
