"""
01
E X E R C I S E 0 1 · P A R T 1 · L I S T S , T U P L E S A N D S O R T I N G
Rank flaky tests
tuples sorting lambda
A flaky test sometimes passes and sometimes fails on the same code. Each tuple holds a test ID, the number
of runs and the number of failures. Return the top flaky tests as (test_id, rate) tuples, where rate is
failures divided by runs, rounded to two places.
Skip tests with no runs. A rate of 0 means the test always passes and 1 means it is simply broken, so leave
both out. Sort by rate, highest first, and break ties by test ID in ascending order.
S T A R T W I T H
def rank_flaky(history, top=3):
...
history = [("TC01", 20, 0), ("TC02", 20, 5), ("TC03", 10, 10),
("TC04", 8, 2), ("TC05", 0, 0), ("TC06", 25, 3),
("TC07", 12, 6)]
T R Y
rank_flaky(history) → [('TC07', 0.5), ('TC02', 0.25), ('TC04', 0.25)]
rank_flaky(history, top=10) → adds ('TC06', 0.12) at the end
rank_flaky([]) → []
HINT A sort key can return a tuple. Negate the rate to sort it in descending order while the ID stays ascending.
"""
# def rank_flaky(history, top=3):
#     flaky_tests = [(test_id, round(failure/runs, 2)) for test_id, runs, failure  in history if runs != 0 and  0 < round(failure/runs, 2) < 1]
#     #print(flaky_tests)
#     #print(sorted(flaky_tests, key=lambda x: x[1]))
#     print(sorted(flaky_tests, key=lambda x: x[1])[::-1][:top])
    

# history = [("TC01", 20, 0), ("TC02", 20, 5), ("TC03", 10, 10),
# ("TC04", 8, 2), ("TC05", 0, 0), ("TC06", 25, 3),
# ("TC07", 12, 6)]

# rank_flaky(history, top=3)
# rank_flaky(history, top=10)
# rank_flaky([])





"""
20
E X E R C I S E 2 0 · P A R T 4 · M U T A B I L I T Y , C O P I E S A N D A F I N A L C H A L L E N G E
Release gate for a chatbot model
nested data comprehensions sets deep copy sorting
Before AIIQ Mart releases a new chatbot model, it runs the same questions on the current model (baseline)
and the new one (candidate). Convert the rows to dictionaries with FIELDS and a comprehension, then write
report(baseline, candidate) that returns a dictionary with:
1. pass_rate : (baseline_pct, candidate_pct) , one decimal place.
2. by_category : {category: (baseline_pct, candidate_pct)} for every category in either run.
3. regressions (passed, now failing), fixes (failing, now passing), missing (only in baseline) and new
(only in candidate): sorted ID lists.
4. latency_p95 : the 95th percentile latency of each run, by the nearest-rank method: sort the values and
take position ceil(0.95 × n) , counting from 1.
5. tokens_change_pct : the change in total tokens, one decimal place.
6. verdict : "BLOCK" if there is any regression, any missing question or a lower pass rate; otherwise
"SHIP" .
The function must not change its inputs. Prove it with a deep copy taken before the call.
S T A R T W I T H
FIELDS = ("id", "category", "passed", "latency_ms", "tokens")
baseline_rows = [
("Q1", "returns", True, 820, 120), ("Q2", "returns", True, 640, 95),
("Q3", "orders", False, 910, 150), ("Q4", "orders", True, 700, 110),
("Q5", "billing", True, 1500, 200), ("Q6", "billing", False, 980, 130),
]
candidate_rows = [
("Q1", "returns", True, 700, 100), ("Q2", "returns", False, 600, 90),
("Q3", "orders", True, 850, 140), ("Q4", "orders", True, 650, 100),
("Q5", "billing", True, 1900, 210), ("Q7", "orders", True, 500, 80),
]

T R Y
report(baseline, candidate)
PASS RATE
66.7 → 83.3
CHANGES
regressions Q2
· fixes Q3 ·
missing Q6 ·
new Q7
LATENCY P95
1500 → 1900
TOKENS
-10.6%
VERDICT
BLOCK
by_category → {'billing': (50.0, 100.0), 'orders': (50.0, 100.0), 'returns': (100.0,
50.0)}
report(baseline, baseline) → verdict 'SHIP'
"""
FIELDS = ("id", "category", "passed", "latency_ms", "tokens")
baseline_rows = [
("Q1", "returns", True, 820, 120), ("Q2", "returns", True, 640, 95),
("Q3", "orders", False, 910, 150), ("Q4", "orders", True, 700, 110),
("Q5", "billing", True, 1500, 200), ("Q6", "billing", False, 980, 130),
]
candidate_rows = [
("Q1", "returns", True, 700, 100), ("Q2", "returns", False, 600, 90),
("Q3", "orders", True, 850, 140), ("Q4", "orders", True, 650, 100),
("Q5", "billing", True, 1900, 210), ("Q7", "orders", True, 500, 80),
]

def pass_rate(result_dict, baseline_rows, candidate_rows):
    baseline_passed = sum(1 for row in baseline_rows if  row[2])
    baseline_total = len(baseline_rows)
    baseline_pass_rate = round((baseline_passed/baseline_total)* 100, 1)
    candidate_passed = sum(1 for row in candidate_rows if  row[2])
    candidate_total = len(candidate_rows)
    candidate_pass_rate = round((candidate_passed/candidate_total)* 100, 1)
    print("pass_rate -> ",(baseline_pass_rate, candidate_pass_rate))
    result_dict.update({'pass_rate' : (baseline_pass_rate, candidate_pass_rate)})

def pct_by_catogery(result_dict, baseline_rows, candidate_rows):
    baseline_rows_catogeries = {
        row[1]  : (round((sum(1 for row in baseline_rows if not row[2]) 
                          / sum(1 for row in baseline_rows if row[2])) * 100, 1)
                   ,
                   round((sum(1 for row in candidate_rows if not row[2]) 
                          / sum(1 for row in candidate_rows if row[2])) * 100, 1)
                   ) for row in candidate_rows
                   
    }
    result_dict.update(baseline_rows_catogeries)
    return result_dict

def changes(result_dict, baseline_rows, candidate_rows):
    regressions = [brow[0] for brow in baseline_rows for crow in candidate_rows if brow[0] == crow[0] and  brow[2] and not crow[2]]
    fixes = [brow[0] for brow in baseline_rows for crow in candidate_rows  if brow[0] == crow[0] and  not brow[2] and  crow[2]]
    missing = [brow[0] for brow in baseline_rows if not brow[0] in [crow[0] for crow in candidate_rows]]
    new = [crow[0] for crow in candidate_rows if not crow[0] in  [brow[0] for brow in baseline_rows]]
    changes = {
            'regressions' : regressions,
            'fixes' : fixes,
            'missing' : missing,
            'new' : new               
        }
    result_dict.update(changes)
    return result_dict    
def report(baseline_rows, candidate_rows):
    result_dict = {}
    pass_rate(result_dict,baseline_rows, candidate_rows)
    pct_by_catogery(result_dict, baseline_rows, candidate_rows)
    changes(result_dict, baseline_rows, candidate_rows)
    print(result_dict)


report(baseline_rows, candidate_rows)