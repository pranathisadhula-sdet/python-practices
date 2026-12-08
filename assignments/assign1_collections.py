######01 Manage a test suite list
# test_suite = ["login", "search", "checkout"]
# test_suite.insert(0, "signup")  # Insert "signup" at index 0
# print(test_suite)  # Output: ['signup', 'login', 'search', 'checkout']
# test_suite.insert(len(test_suite), "logout")  # Insert "profile" at the end
# print(test_suite) 
# test_suite.remove("search")
# print(test_suite) 
######01 Manage a test suite list

"""02
E X E R C I S E 0 2 · P A R T 1 · L I S T S A N D T U P L E S
Response time statistics
lists input and conversions try and except
Ask for API response times in milliseconds, separated by commas. Split the text and convert each part to an
integer. Catch ValueError and print “Enter whole numbers separated by commas” .
Otherwise, print the original list, a sorted copy, the fastest and slowest times, and the average rounded to one
decimal place. The original list must keep its order, so use sorted() , not .sort() .
T R Y
120, 340, 95, 405 → sorted [95, 120, 340, 405], fastest 95, slowest 405, average 240.0
120, 3x0, 95 → whole numbers message
120,,95 → whole numbers message
HINT int() ignores surrounding spaces, so int(" 340") returns 340.
"""
# try:
#     api_responses = input("enter a list of API response times in milliseconds, seperated by commas : ")
#     print(api_responses)
#     api_resp_list = []
#     for each_resp_time in api_responses.split(","):
#         api_resp_list.append(int(each_resp_time))
#     print(api_resp_list)
#     sorted_list = sorted(api_resp_list)
#     print(sorted_list)
#     print("slowest :",sorted_list[len(sorted_list)-1])
#     print("fastest : ",sorted_list[0])
    
#     sum = 0
#     for each_sorted_rt in sorted_list:
#         sum += each_sorted_rt
#     avg = float(sum/len(sorted_list))
#     print("avg :", avg)
# except ValueError:
#     print("Enter whole numbers separated by commas")


"""
03 Split tests into batches
lists slicing loops
Create a list of ten test IDs, "TC01" to "TC10" . Use slicing to print the first three IDs (a quick smoke run),
the last two, every second ID, and the whole list reversed.
Then print the list in batches of four, one batch per line, using a loop and slicing.
E X P E C T
first three → ['TC01', 'TC02', 'TC03']
last two → ['TC09', 'TC10']
every second → ['TC01', 'TC03', 'TC05', 'TC07', 'TC09']
reversed → ['TC10', 'TC09', ... , 'TC01']
batches → TC01–TC04, then TC05–TC08, then ['TC09', 'TC10']
HINT range(0, len(ids), 4) gives the start position of each batch.

"""

# test_ids = ['TC01', 'TC02', 'TC03','TC04', 'TC05', 'TC06', 'TC07', 'TC08', 'TC09', 'TC10']
# print("test_ids :",test_ids)
# print("a quick smoke run :", test_ids[:3])
# print("last two :", test_ids[-2:])
# print("every second :",test_ids[::2])
# print("reversed list :",test_ids[::-1])    
# tc_id_len = len(test_ids)
# i = 0
# for i in range(0, tc_id_len, 4):
#     print(f"batches {i}:",test_ids[i:i+4])


"""
04
E X E R C I S E 0 4 · P A R T 1 · L I S T S A N D T U P L E S
Model settings in a tuple
tuples try and except
A test run must not change the model settings by accident, so they are stored in a tuple: model name,
temperature and maximum tokens. Unpack the tuple into three variables and print them.
Then try to change the temperature with config[1] = 0.7 . Catch TypeError and print “Tuples cannot be
changed” . Finally, build a new tuple with temperature 0.7 and print both tuples.
S T A R T W I T H
config = ("aiiq-chat-v2", 0.2, 512)
E X P E C T
unpacked → aiiq-chat-v2 0.2 512
config[1] = 0.7 → Tuples cannot be changed
old tuple → ('aiiq-chat-v2', 0.2, 512)
new tuple → ('aiiq-chat-v2', 0.7, 512)
HINT A tuple with one item needs a comma: (0.7,) .
"""

# test_config = ("aiiq-chat-v2", "0.2", "512")
# print(test_config)
# model_name, temp, max_tokens = test_config
# print(f"unpacked model_name : {model_name}, temp : {temp}, max_tokens : {max_tokens}" )
# updated_config = list(test_config)
# print(updated_config)
# updated_config[1] = "0.7"
# print("old tuple ", test_config)
# print("new tuple ",tuple(updated_config))


"""05
E X E R C I S E 0 5 · P A R T 1 · L I S T S A N D T U P L E S
Check intent predictions
tuples lists loops
An intent classifier for the AIIQ Mart support bot reads a customer message and returns an intent label. Each
test case below is a tuple of message, expected intent and actual intent.
Loop over the list, unpack each tuple in the for statement, and print PASS or FAIL for each message. For a
failure, also print the expected and actual intents. End with the score.
S T A R T W I T H
cases = [
("Where is my order?", "order_status", "order_status"),
("Cancel my order", "cancel_order", "cancel_order"),
("I want a refund", "refund", "cancel_order"),
("Change my address", "update_address", "update_address"),
("Talk to a human", "agent_handoff", "refund"),
]
E X P E C T
row 1 → PASS | Where is my order?
row 3 → FAIL | I want a refund | expected refund got cancel_order
last line → 3/5 passed"""

# cases = [
# ("Where is my order?", "order_status", "order_status"),
# ("Cancel my order", "cancel_order", "cancel_order"),
# ("I want a refund", "refund", "cancel_order"),
# ("Change my address", "update_address", "update_address"),
# ("Talk to a human", "agent_handoff", "refund"),
# ]
# pass_count = 0
# for each_case in cases:
#     msg, expected_intent, actual_intent = each_case
#     if expected_intent == actual_intent:
#         print("PASS |", msg)
#         pass_count += 1
#     else:
#         print(f"FAIL | {msg} | expected {expected_intent} got {actual_intent}")

# print(f"{pass_count}/{len(cases)} passed")


"""06
E X E R C I S E 0 6 · P A R T 2 · D I C T I O N A R I E S A N D S E T S
Look up a test result
dictionaries string methods
Create the dictionary below. Add TC04 with status "skip" , change TC02 to "pass" , and remove TC03 with
pop() , printing the status it had. Print the dictionary.
Then ask for a test ID, ignoring capitalization and surrounding spaces, and print its status. Use get() so that
an unknown ID prints “Test not found” without an error.
S T A R T W I T H
results = {"TC01": "pass", "TC02": "fail", "TC03": "pass"}
T R Y
tc04 → skip
" TC02 " → pass
TC03 → Test not found"""

# results = {"TC01": "pass", "TC02": "fail", "TC03": "pass"}
# print(results)
# results.update({"TC04": "skip"})
# print(results)
# results.update({"TC02": "pass"})
# print(results)
# removed_status = results.pop("TC03")
# print(f"removed TC03 and its status : {removed_status}")
# print(results)
# input_key = input("enter a test ID :").upper().strip()
# print(results.get(input_key, "Test not found"))

"""07
E X E R C I S E 0 7 · P A R T 2 · D I C T I O N A R I E S A N D S E T S
Count predicted labels
dictionaries loops
A sentiment model labelled eight product reviews. Count how many times each label appears, using a
dictionary and get() . Print each label with its count, then the most common label.
S T A R T W I T H
predictions = ["positive", "negative", "positive", "neutral",
"positive", "negative", "neutral", "positive"]
E X P E C T
counts → positive 4, negative 2, neutral 2
most common → positive
HINT max(counts, key=counts.get) returns the key with the largest value
"""

# predictions = ["positive", "negative","negative","negative","negative", "positive", "neutral","positive", "negative", "neutral", "positive"]
# pred_count = {}
# for each_pred in predictions:
#     pred_count.update({
#             each_pred : pred_count.get(each_pred, 0)+1
#             })
# print(pred_count) 
# print(max(pred_count, key=pred_count.get))
    
"""08
E X E R C I S E 0 8 · P A R T 2 · D I C T I O N A R I E S A N D S E T S
Merge test configurations
dictionaries sets
Merge the default settings with the overrides for one test run, so that the override values win. Print the
merged dictionary.
Then use set operations on the keys to print, in sorted order, which keys were overridden and which keys are
new. Print the default dictionary last to confirm that it did not change.
S T A R T W I T H
default = {"model": "aiiq-chat-v2", "temperature": 0.7,
"max_tokens": 256, "timeout": 30}
override = {"temperature": 0.0, "timeout": 60, "seed": 42}
E X P E C T
merged → {'model': 'aiiq-chat-v2', 'temperature': 0.0, 'max_tokens': 256, 'timeout': 60,
'seed': 42}
overridden → ['temperature', 'timeout']
new → ['seed']
HINT default | override merges two dictionaries (Python 3.9 or later). dict.keys() supports & and - like a
set.
"""
    
# default = {"model": "aiiq-chat-v2", "temperature": 0.7,"max_tokens": 256, "timeout": 30}   
# override = {"temperature": 0.0, "timeout": 60, "seed": 42}
# print(default)
# merged = default | override
# print("merged ",merged)
# print("overriden ", default.keys() & override.keys())
# print("new ", merged.keys() - default.keys())


"""
09 E X E R C I S E 0 9 · P A R T 2 · D I C T I O N A R I E S A N D S E T S
Find duplicate test IDs
sets loops
A test runner reported the IDs below. Some tests ran twice, which usually points to a bug in the runner. Print
the total number of IDs and the number of unique IDs.
Then loop over the list with a seen set to find the duplicates, and print them in sorted order.
S T A R T W I T H
run_ids = ["TC01", "TC02", "TC03", "TC02", "TC04", "TC01", "TC05"]
E X P E C T
total and unique → Total: 7 Unique: 5
duplicates → ['TC01', 'TC02']
!
Sets have no fixed order. Wrap a set in sorted() whenever you print it, so that your output is the same on
every run.
"""

# from collections import Counter
# run_ids = ["TC01", "TC02", "TC03", "TC02", "TC04", "TC01", "TC05"]
# print(run_ids)
# print("total test runs : ", len(run_ids))
# run_ids_set = set(run_ids)
# print(run_ids_set)
# print("unique test runs : ", len(run_ids_set))
# dups = [dup_test_id  for dup_test_id , n in Counter(run_ids).items() if n > 1]
# print("duplicates :", dups)
"""10
E X E R C I S E 1 0 · P A R T 2 · D I C T I O N A R I E S A N D S E T S
Compare two test runs
sets
Use set operations to compare yesterday's failures with today's. Print the tests that were fixed, the new
failures, the tests still failing, and every test that failed on either day.
Then check with <= (subset) whether the evaluation dataset covers every required label, and print the
missing labels.
S T A R T W I T H
yesterday = {"TC02", "TC05", "TC07", "TC09"}
today = {"TC05", "TC09", "TC11"}
required = {"positive", "negative", "neutral"}
in_dataset = {"positive", "negative"}
E X P E C T
fixed → ['TC02', 'TC07']
new failures → ['TC11']
still failing → ['TC05', 'TC09']
either day → ['TC02', 'TC05', 'TC07', 'TC09', 'TC11']
labels → covered False, missing ['neutral']
"""
# yesterday = {"TC02", "TC05", "TC07", "TC09"}
# today = {"TC05", "TC09", "TC11"}
# print("yesterday :", yesterday)
# print("today :", today)
# print("fixed :", yesterday - today)
# print("new failures :", today - yesterday)
# print("still failing :", yesterday & today)
# print("either day :",yesterday | today)
# required = {"positive", "negative", "neutral"}
# in_dataset = {"positive", "negative"}
# missing = required - in_dataset
# covered = required <= in_dataset
# print(f"labels -> covered {covered}, missing {missing}")

"""
11
E X E R C I S E 1 1 · P A R T 3 · E N U M E R A T E , E N U M A N D C O M P R E H E N S I O N S
Numbered test steps
enumerate try and except
Print the test steps below as a numbered list that starts from 1, using enumerate() . Then ask for a step
number and print that step. Print “Enter a whole number” for non-integer input and “No such step” for
numbers outside the list.
S T A R T W I T H
steps = ["Open the app", "Enter username", "Enter password",
"Click Sign in", "Check the dashboard loads"]
T R Y
list → Step 1: Open the app ... Step 5: Check the dashboard loads
4 → Click Sign in
9 → No such step
two → whole number message
"""
# steps = ["Open the app", "Enter username", "Enter password","Click Sign in", "Check the dashboard loads"]
# try:
#     step = int(input("enter a step number :"))
#     if step not in range(1, len(steps)):
#             print(f"{step} -> no such step")
#     else:
#         for index, each_step in enumerate(steps, 1):
#             if index == step:
#                 print(f"{step} ->{each_step}")
#                 break
            

# except:
#     print("Enter a whole number")    

"""
12
E X E R C I S E 1 2 · P A R T 3 · E N U M E R A T E , E N U M A N D C O M P R E H E N S I O N S
Find the failing positions
enumerate lists
Use enumerate() to collect the position of every "fail" , counting from 1. Print the positions and the first
failure. If there are no failures, print “No failures” . Test your program with both lists.
S T A R T W I T H
run_1 = ["pass", "fail", "pass", "fail", "skip"]
run_2 = ["pass", "pass", "skip"]
E X P E C T
run_1 → Failed at: [2, 4], First failure: 2
run_2 → Failed at: [], No failures
"""
# run_1 = ["pass", "fail", "pass", "fail", "skip"]
# run_2 = ["pass", "pass", "skip"]
# failure_steps = []
# for index, each_step in enumerate(run_2, 1):
#     if each_step.lower() == "fail":
#         failure_steps.append(index)
# try:        
#     print(f"failed at {failure_steps}, first failure {failure_steps[0]}")    
# except:
#     print(f"failed at {failure_steps}, No failures")  
    
"""13
E X E R C I S E 1 3 · P A R T 3 · E N U M E R A T E , E N U M A N D C O M P R E H E N S I O N S
Test status as an enumeration
Enum try and except
Free text such as "Pass" , "passed" and "PASS " makes test reports hard to compare. An enumeration
( Enum ) fixes the set of allowed values. Define the Status enumeration below and print all its values with a
list comprehension.
Ask for a status, remove surrounding spaces, convert it to lower case, and turn it into a member with
Status(text) . Catch ValueError and print “Unknown status” . Otherwise, print the member's name and
value , and whether it is Status.FAIL .
S T A R T W I T H
from enum import Enum
class Status(Enum):
PASS = "pass"
FAIL = "fail"
SKIP = "skip"
BLOCKED = "blocked"
T R Y
values → ['pass', 'fail', 'skip', 'blocked']
" FAIL " → FAIL fail True
Blocked → BLOCKED blocked False
passed → Unknown status
"""
# from enum import Enum
# class Status(Enum):
#     PASS = "pass"
#     FAIL = "fail"
#     SKIP = "skip"
#     BLOCKED = "blocked"

# print([status.value for status in Status]) ##list comprehension
# try:
#     status_input = input("enter a status :").strip().lower()
#     print(Status(status_input).name, Status(status_input).value, True if Status(status_input).value == Status.FAIL.value else False)
# except ValueError:
#     print("Unknown status")

"""
14
E X E R C I S E 1 4 · P A R T 3 · E N U M E R A T E , E N U M A N D C O M P R E H E N S I O N S
Confidence scores with list comprehensions
comprehensions ternary expressions
A model returned confidence scores from 0 to 1. Write one list comprehension for each result: the scores as
whole percentages (use round() ), only the scores of 0.75 or more, a label "high" or "low" for each score
(0.75 or more is high), and the number of scores below 0.5.
S T A R T W I T H
scores = [0.91, 0.45, 0.78, 0.30, 0.99, 0.62]
E X P E C T
percentages → [91, 45, 78, 30, 99, 62]
0.75 or more → [0.91, 0.78, 0.99]
labels → ['high', 'low', 'high', 'low', 'high', 'low']
below 0.5 → 2
HINT Write the first one as a normal for loop, then rewrite it as a comprehension and check that the output is the
same.
"""
# scores = [0.91, 0.45, 0.78, 0.30, 0.99, 0.62]
# print(scores)
# percentages = [round(each_score*100) for each_score in scores]
# print(percentages)
# #scores_above_75 = [each_score if each_score >= 0.75 else "" for each_score in scores]
# scores_above_75 = [each_score for each_score in scores if each_score >= 0.75 ]
# print(scores_above_75)
# labels = ["high" if each_score >= 0.75 else "low" for each_score in scores ]
# print(labels)
# scores_below_50 = [each_score for each_score in scores if each_score < 0.5 ]
# print(len(scores_below_50))


"""
15
E X E R C I S E 1 5 · P A R T 3 · E N U M E R A T E , E N U M A N D C O M P R E H E N S I O N S
Dictionary and set comprehensions
comprehensions dictionaries sets string methods
Use a dictionary comprehension to keep only the tests that took more than 2 seconds. Use a set
comprehension to collect the unique email domains in lower case, and print them sorted. Finally, use a
dictionary comprehension to convert every time to milliseconds, and print the value for "search" .
S T A R T W I T H
timings = {"login": 1.2, "search": 3.4, "checkout": 2.8,
"logout": 0.6, "profile": 2.0}
emails = ["qa1@aiiqmart.example", "dev@aiiqpay.example",
"QA2@AIIQMart.example", "ops@aiiqcloud.example"]
E X P E C T
slow tests → {'search': 3.4, 'checkout': 2.8}
domains → ['aiiqcloud.example', 'aiiqmart.example', 'aiiqpay.example']
search in ms → 3400.0
! "profile" takes exactly 2.0 seconds, so it is not slow. Check that you used > and not >= .
"""

# timings = {"login": 1.2, "search": 3.4, "checkout": 2.8,"logout": 0.6, "profile": 2.0}
# print(timings)
# emails = ["qa1@aiiqmart.example", "dev@aiiqpay.example","QA2@AIIQMart.example", "ops@aiiqcloud.example"]
# # for index, (key, value) in enumerate(students.items()):
# #     print(f"{key}:{value}")
# slow_tests = {key:value for index, (key, value) in enumerate(timings.items()) if value > 2.0}
# print(slow_tests)
# #print("["+fav_lang[fav_lang.find("powerful"):fav_lang.find("powerful")+len("powerful")]+"]")
# sorted_emails = {each_email.lower()[each_email.find("@")+1:] for index, each_email in enumerate(emails) }
# print(sorted_emails)

# millisec_timings = {key:value*1000 for index, (key, value) in enumerate(timings.items())}
# print(millisec_timings)
# print(millisec_timings.get("search"))

"""16
E X E R C I S E 1 6 · P A R T 4 · N E S T E D D A T A
Read a list of test results
nested data loops
Each test result is a dictionary inside a list. Print one line per test with its ID, module, status and time. Then
print the total time rounded to one decimal place, the IDs of the failed tests, and the module of the fourth
result.
S T A R T W I T H
E X P E C T
first line → TC01 login pass 1.4
total time → 10.2
failed → ['TC02', 'TC03']
fourth module → search
! Exercises 17 and 25 use this same results list. Keep it in a file you can copy from
"""

# results = [
# {"id": "TC01", "module": "login", "status": "pass", "time": 1.4},
# {"id": "TC02", "module": "login", "status": "fail", "time": 2.6},
# {"id": "TC03", "module": "search", "status": "fail", "time": 0.9},
# {"id": "TC04", "module": "search", "status": "pass", "time": 3.1},
# {"id": "TC05", "module": "checkout", "status": "skip", "time": 0.0},
# {"id": "TC06", "module": "checkout", "status": "pass", "time": 2.2},
# ]

# each_line = [list(each_test_result.values()) for i, each_test_result in enumerate(results)]  
# print(each_line)
# total_time = 0

# for i, el in enumerate(each_line):
#     for j, el_i in enumerate(el):
#         print(el_i, end=" ")
#         if type(el_i) == float:
#             total_time += el_i
#     print()
   
# print(total_time)  
# failed = [each_test["id"] for each_test in results  if each_test["status"] == "fail"]  
# print(failed)  
# print()    
    
        
"""
17
E X E R C I S E 1 7 · P A R T 4 · N E S T E D D A T A
Group tests by module
nested data dictionaries
Using the results list from exercise 16, build a dictionary that maps each module to a list of its test IDs.
Print the dictionary and the number of tests in each module. Then print the last test ID of the search module
with a single expression.
E X P E C T
grouped → {'login': ['TC01', 'TC02'], 'search': ['TC03', 'TC04'], 'checkout': ['TC05',
'TC06']}
counts → login 2, search 2, checkout 2
last search test → TC04
HINT setdefault(key, []) returns the list stored under key , and creates an empty one first if the key is missing.
""" 
results = [
{"id": "TC01", "module": "login", "status": "pass", "time": 1.4},
{"id": "TC02", "module": "login", "status": "fail", "time": 2.6},
{"id": "TC03", "module": "search", "status": "fail", "time": 0.9},
{"id": "TC04", "module": "search", "status": "pass", "time": 3.1},
{"id": "TC05", "module": "checkout", "status": "skip", "time": 0.0},
{"id": "TC06", "module": "checkout", "status": "pass", "time": 2.2},
]
# # res_dict1 = {}
# # for module in set(result['module'] for result in results):
# #         for result in results:
# #             if result['module'] == module:
# #                 res_dict1.setdefault(module, []).append(result['id'])
    
                
        
# # print(res_dict1)      
# res_dict2 = {}
# module_set =  {result['module'] for result in results}
# print(module_set)
# for each_module in module_set:
#     for each_res in results:
#         if each_res['module'] == each_module:
#             res_dict2.setdefault(each_module, []).append(each_res['id'])
            
# print(res_dict2)            

# # res_dict = {module : [result['id'] 
# #                       for result in results if result['module'] == module] 
# #                         for module in set(result['module'] for result in results) }
# # print(res_dict)

    
# print(res_dict2["search"][len(res_dict2["search"])-1])       




"""
18
E X E R C I S E 1 8 · P A R T 4 · N E S T E D D A T A
Read an AI API response
nested data dictionaries
Chat APIs return nested JSON, which Python reads as dictionaries and lists. From response , print the
answer text, the finish reason and the total number of tokens (prompt plus completion).
Then handle broken safely: print “No answer in response” when choices is empty, and use get() to
print “Usage missing” when usage is absent. Neither case may raise an error.
S T A R T W I T H
response = {
"id": "resp_101",
"model": "aiiq-chat-v2",
"choices": [
{
"index": 0,
"message": {"role": "assistant",
"content": "Your order ships in 2 days."},
"finish_reason": "stop",
}
],
"usage": {"prompt_tokens": 42, "completion_tokens": 9},
}
broken = {"id": "resp_102", "choices": []}
E X P E C T
answer → Your order ships in 2 days.
finish reason → stop
total tokens → 51
broken → No answer in response, then Usage missing
"""
# response = {
# "id": "resp_101",
# "model": "aiiq-chat-v2",
# "choices": [
# {
# "index": 0,
# "message": {"role": "assistant",
# "content": "Your order ships in 2 days."},
# "finish_reason": "stop",
# }
# ],
# "usage": {"prompt_tokens": 42, "completion_tokens": 9},
# }
# print(response)
# broken = {"id": "resp_102", "choices": []}
# print(broken)

# anwser = response["choices"][0]["message"]["content"]
# print("anwser ->",anwser)
# finish_reason = response["choices"][0]["finish_reason"]
# print("finish_reason ->", finish_reason)
# total_tokens = response["usage"]["prompt_tokens"] + response["usage"]["completion_tokens"]
# print("total_tokens ->", total_tokens) 


"""
19
E X E R C I S E 1 9 · P A R T 4 · N E S T E D D A T A
Score a chatbot evaluation set
nested data enumerate string methods
Each row holds a question, the expected answer and the bot's actual answer. A row passes when the two
answers match after you remove surrounding spaces and ignore capitalization.
Print the pass rate with one decimal place. Then print every failing row with its row number, counting from 1.
S T A R T W I T H
dataset = [
{"question": "Return window?", "expected": "30 days",
"actual": "30 days"},
{"question": "Delivery fee?", "expected": "Rs 50",
"actual": " rs 50 "},
{"question": "COD allowed?", "expected": "Yes", "actual": "No"},
{"question": "Support hours?", "expected": "9 am to 9 pm",
"actual": "9 am to 6 pm"},
]
E X P E C T
pass rate → Pass rate: 50.0%
failure → 3. COD allowed? expected 'Yes' got 'No'
failure → 4. Support hours? expected '9 am to 9 pm' got '9 am to 6 pm'
! Row 2 must pass. If it fails, check how you clean the answers before comparing them.
"""
# dataset = [
# {"question": "Return window?", "expected": "30 days",
# "actual": "30 days"},
# {"question": "Delivery fee?", "expected": "Rs 50",
# "actual": " rs 50 "},
# {"question": "COD allowed?", "expected": "Yes", "actual": "No"},
# {"question": "Support hours?", "expected": "9 am to 9 pm",
# "actual": "9 am to 6 pm"},
# ]
# dataset_size = len(dataset)   
# print("len ->", dataset_size)
# count = 0
# for each_dataset in dataset:
#     if each_dataset["expected"].strip().lower() == each_dataset["actual"].strip().lower():
#         count = count + 1
        
# pass_rate = float((count/dataset_size)*100)
# print("pass_rate ->", pass_rate)
# # each_line = [list(each_test_result.values()) for i, each_test_result in enumerate(results)]  
# failed_row = [f"failure ->{index} {each_dataset['question']} expected {each_dataset['expected']} got {each_dataset['actual']}" 
#               for index, each_dataset in enumerate(dataset, 1) if each_dataset["expected"].strip().lower() != each_dataset["actual"].strip().lower() ]
# print(failed_row)


"""
20
E X E R C I S E 2 0 · P A R T 4 · N E S T E D D A T A
Metrics from a confusion matrix
nested data comprehensions
A spam filter was tested on 100 emails. The result is a 2 × 2 list of lists called a confusion matrix. Row 0
holds emails that really are spam and row 1 holds emails that are not. Column 0 means the model predicted
spam and column 1 means it predicted not spam.
Read the four values with matrix[row][column] : tp = matrix[0][0] , fn = matrix[0][1] , fp =
matrix[1][0] and tn = matrix[1][1] . Print the total, the accuracy (tp + tn) / total , the precision tp
/ (tp + fp) and the recall tp / (tp + fn) , each rounded to two decimal places. Finally, print column 0
with a list comprehension.
S T A R T W I T H
matrix = [[50, 10],
[5, 35]]
E X P E C T
total → 100
accuracy → 0.85
precision → 0.91
recall → 0.83
column 0 → [50, 5]
"""
# matrix = [[50, 10],
#           [5, 35]]

# # totl = 0
# # for row in matrix :
# #     for ele in row:
# #         totl += ele
# #print(totl) 
# # total = sum(tp, fn, fp, tn ) --> this doesnt work
# total = sum(element for row in matrix for element in row)
# print("total -> ", total)

# values = [element for row in matrix for element in row]
# # unpacking all values 
# tp, fn, fp, tn = values
# accuracy = round((tp+tn)/total, 2)
# precision = round(tp / (tp+fp), 2)
# recall = round(tp / (tp+fn), 2)
# print("accuracy ->", accuracy)
# print("precision ->", precision)
# print("recall ->", recall)
# column = [row[0] for row in matrix ]
# print(column)




