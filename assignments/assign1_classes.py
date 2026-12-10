"""
01
E X E R C I S E 0 1 · P A R T 1 · C L A S S E S A N D O B J E C T S
Describe a test case
class __init__ self default values
A test case has an ID, the module it tests and a priority. Write a class TestCase whose __init__ takes
test_id , module and priority , with "medium" as the default priority. Store each value on self .
Add a method describe() that returns text such as TC01 (login, high) . Print both descriptions, change
the priority of search to "low" and describe it again. Finish by printing vars(login) and whether login
and search are the same object.
START WITH
login = TestCase("TC01", "login", "high")
search = TestCase("TC02", "search")
EXPECT
login.describe() → TC01 (login, high)
search.describe() → TC02 (search, medium)
after the change → TC02 (search, low)
vars(login) → {'test_id': 'TC01', 'module': 'login', 'priority': 'high'}
login is search → False
"""
# class TestCase:
#     def __init__(self, test_id, module, proirity = "medium"):
#         self.test_id = test_id
#         self.module = module
#         self.proirity = proirity 
        
#     def describe(self):
#         print(f"{self.test_id} ({self.module}, {self.proirity})")
    
# def vars(testcase):
#     print(testcase.__dict__)
 
# login = TestCase("TC01", "login", "high")
# search = TestCase("TC02", "search")

# login.describe() 
# search.describe()
# vars(login)

# print("login is search ->", login == search)

"""02
E X E R C I S E 0 2 · P A R T 1 · C L A S S E S A N D O B J E C T S
A test run with no arguments
__init__ no parameters instance variables
Some objects need no data to start. Write a class TestRun whose __init__ takes no arguments besides
self . It sets environment to "staging" , results to an empty list and finished to False .
Add add(test_id, status) , which appends the pair to results , and finish() , which sets finished to
True and returns the number of failures. Add every pair from results below to one run and finish it. Then
create a second run and check that its list is still empty.
START WITH
results = [("TC01", "pass"), ("TC02", "fail"), ("TC03", "pass"), ("TC04", "fail")]
EXPECT
run.environment → staging
results recorded → 4
run.finish() → 2
run.finished → True
second.results → []
run.results is second.results → False
HINT Create the empty list inside __init__ . A list created once, at class level, would be shared by every run.
"""

# class TestRun:
#     def __init__(self):
#         self.environment = "staging"
#         self.results : list = []
#         self.finished = False
        
#     def add(self,test_id, status):
#         self.results.append((test_id, status))
        
#     def finish(self):
#         self.finished = True
#         return sum(1 for row in self.results if  row[1] == 'fail')
    
# results = [("TC01", "pass"), ("TC02", "fail"), ("TC03", "pass"), ("TC04", "fail")]   
# run = TestRun()
# for each_result in results:
#     test_id, status = each_result
#     run.add(test_id, status)
# print("run.environment → ",run.environment)
# print("results recorded ->",len(run.results))
# print("run.finish() ->",run.finish())
# print("run.finished ->", run.finished)
# second = TestRun()
# print(second.results)
            
"""
03
E X E R C I S E 0 3 · P A R T 1 · C L A S S E S A N D O B J E C T S
See __new__ run before __init__
__new__ __init__ cls object creation
Python creates an object in two steps. __new__(cls, ...) makes the object and returns it;
__init__(self, ...) then fills it in. __init__ runs only when __new__ returns an object of the class.
Write a class Session with both methods. __new__(cls, user) prints which session it creates and returns
super().__new__(cls) . If user is empty, it prints a refusal and returns None instead.
__init__(self, user) prints a line, then stores user and sets logged_in to True . Match the printed text
in the EXPECT box exactly.
START WITH
session = Session("qa_bot")
print(session.user, session.logged_in)
empty = Session("")
print(empty)
EXPECT
__new__ creates a Session for qa_bot
__init__ stores qa_bot
qa_bot True
__new__ refuses an empty user
None
HINT object.__new__ takes only the class, so call super().__new__(cls) without user .
"""
# class Session:
#     def __new__(cls, user):
#         if user == "":
#             print("__new__ refuses an empty user")
#             return None
#         print("__new__ creates a new session for ", user)
#         return super().__new__(cls)
    
#     def __init__(self, user):
#         print('__init__ stores qa_bot')
#         self.user = user
#         self.logged_in = True
        
# session = Session("qa_bot")
# print(session.user, session.logged_in)
# empty = Session("")
# print(empty)   

"""
04
E X E R C I S E 0 4 · P A R T 1 · C L A S S E S A N D O B J E C T S
Normalise test IDs with __new__
__new__ str subclass immutable ValueError
A str cannot change after it is created, so __init__ is too late to change its text. Write a class
TestId(str) and override __new__(cls, raw) : keep only the digits of raw , then create the string with
super().__new__(cls, f"TC{int(digits):03d}") .
If raw has no digits, raise ValueError with a message such as no digits in 'login' . Normalise every ID
in raw_ids , count the unique ones with a set, and check that a TestId is still a str with all the usual
methods.
START WITH
raw_ids = ["tc7", " TC07 ", "tc-007", "TC120"]
EXPECT
normalised → ['TC007', 'TC007', 'TC007', 'TC120']
unique IDs → 2
isinstance(ids[0], str) → True
ids[3].lower() → tc120
TestId("login") → ValueError: no digits in 'login'
"""  
# import re         
# class TestId(str):
#     def __new__(cls, raw:str):
#         digits = re.sub(r'\D', '', raw)
#         if not digits:
#             print(f"no digits in {raw}")
#             return None
#         return super().__new__(cls,f"TC{int(digits):03d}")
    
#     def __init__(self, raw):
#         super().__init__()
 
# raw_ids = ["tc7", " TC07 ", "tc-007", "TC120"] 
# normalised = [TestId(each_id) for each_id in raw_ids]   
# print("normalised ->", normalised)
# print("unique IDs →", len(set(normalised)))
# print('isinstance(ids[0], str) ->',isinstance(normalised[0], str) )
# print('ids[3].lower() ->', normalised[3].lower())
# TestId("login")

"""
05
E X E R C I S E 0 5 · P A R T 2 · C L A S S V A R I A B L E S A N D C L A S S M E T H O D S
Count the tests you create
class variable instance variable @classmethod cls
A class variable belongs to the class and is shared by every object; an instance variable belongs to one
object. Write a class TestCase with two class variables: framework = "pytest" and created = 0 .
Its __init__(self, test_id, module) stores both values on self and adds one to TestCase.created .
Add a class method count(cls) that returns cls.created . Print the count through the class and through
one object, the framework seen from two objects, and whether framework is stored in the object itself.
START WITH
tests = [TestCase("TC01", "login"), TestCase("TC02", "search"),
TestCase("TC03", "checkout")]
EXPECT
TestCase.count() → 3
tests[0].count() → 3
framework of two objects → pytest pytest
"framework" in vars(tests[0]) → False
vars(tests[0]) → {'test_id': 'TC01', 'module': 'login'}
"""

# class TestCase:
#     framework :str='pytest'
#     created:int = 0
#     def __init__(self, test_id, module):
#         self.test_id = test_id
#         self.module =module
#         TestCase.created += 1
   
#     @classmethod 
#     def count(cls):
#         return cls.created   
    
# tests = [TestCase("TC01", "login"), TestCase("TC02", "search"),TestCase("TC03", "checkout")]
# print(TestCase.count())
# print(tests[0].count())
# print(tests[0].framework)
# print("framework in vars(tests[0])" , "framework" in vars(tests[0]))
# print("vars(tests[0]) → ", {'test_id': 'TC01', 'module': 'login'})

"""
06
E X E R C I S E 0 6 · P A R T 2 · C L A S S V A R I A B L E S A N D C L A S S M E T H O D S
Change a shared setting
class variable shadowing @classmethod
Write a class ApiTest with two class variables, base_url = "https://staging.example.com" and
timeout = 10 . Its __init__ stores an endpoint , and url() returns the base URL followed by the
endpoint.
Add a class method use_environment(cls, name) that sets cls.base_url to
f"https://{name}.example.com" . Switch to "qa" and show that both objects follow the change. Then set
orders.timeout = 30 and compare the timeout of login , of orders and of the class.
START WITH
login = ApiTest("/login")
orders = ApiTest("/orders")
EXPECT
login.url() → https://staging.example.com/login
after use_environment("qa") → https://qa.example.com/login https://qa.example.com/orders
login, orders, ApiTest timeout → 10 30 10
vars(orders) → {'endpoint': '/orders', 'timeout': 30}
HINT Assigning through an object creates an instance variable that hides the class variable for that one
object.
"""
# class ApiTest:
#     base_url = "https://staging.example.com"
#     timeout = 10
    
#     def __init__(self, endpoint):
#         self.endpoint = endpoint
    
#     def url(self):
#         return self.base_url+self.endpoint
    
#     @classmethod
#     def use_environment(cls, name):
#         cls.base_url = f"https://{name}.example.com"

# login = ApiTest("/login")
# orders = ApiTest("/orders")      

# print(login.url())  
# print(orders.url())  
# login.use_environment("qa")
# orders.use_environment("qa")
# print(login.url())  
# print(orders.url())  
# orders.timeout = 30
# print("login, orders, ApiTest timeout →" , login.timeout, orders.timeout, ApiTest.timeout)

"""07
E X E R C I S E 0 7 · P A R T 2 · C L A S S V A R I A B L E S A N D C L A S S M E T H O D S
Build objects from data with cls
@classmethod alternative constructor cls subclass
A class method that returns a new object is called an alternative constructor. Write a class Defect with
__init__(self, bug_id, title, severity) and a method summary() that returns text such as
BUG-101 [high] Login button hidden .
Add two class methods. from_line(cls, line) splits a line on " | " . from_dict(cls, record) reads a
dictionary and uses "medium" when there is no "severity" key. Both must create the object with
cls(...) , not Defect(...) , so that a subclass gets objects of its own type. Test this with an empty
subclass UiDefect(Defect) .
START WITH
line = "BUG-101 | Login button hidden | high"
record = {"id": "BUG-102", "title": "Search is slow"}
EXPECT
Defect.from_line(line) → BUG-101 [high] Login button hidden
Defect.from_dict(record) → BUG-102 [medium] Search is slow
type(UiDefect.from_line(line)) → UiDefect
type(UiDefect.from_dict(record)) → UiDefect
"""
# class Defect:
    
#     def __init__(self, bug_id, title, severity):
#         self.bug_id = bug_id
#         self.title = title
#         self.severity = severity
        
#     def summary(self):
#         return f"{self.bug_id} [{self.severity}] self.title"
#     @classmethod
#     def from_line(cls, line:str):
#         line.split('|')
            
        
"""08
E X E R C I S E 0 8 · P A R T 2 · C L A S S V A R I A B L E S A N D C L A S S M E T H O D S
Numbers that never repeat
class variable type(self) subclass debugging
Each test step must get a unique number. The Step class below reads and updates its counter through
type(self) . Run the code and print the step numbers: the last step gets a number that was already used.
Explain in one sentence why, then fix Step so the numbers are 1 to 5. Before and after the fix, print
"next_number" in vars(ApiStep) to see whether ApiStep has a counter of its own.
START WITH
class Step:
next_number = 1
def __init__(self, action):
self.action = action
self.number = type(self).next_number
type(self).next_number += 1
class ApiStep(Step):
pass
steps = [Step("open"), Step("login"), ApiStep("GET /orders"),
ApiStep("POST /cart"), Step("logout")]
EXPECT
numbers before the fix → [1, 2, 3, 4, 3]
ApiStep has its own counter → True
numbers after the fix → [1, 2, 3, 4, 5]
ApiStep has its own counter → False
"""
class Step:
    next_number:int = 1
    def __init__(self, action):
        self.action = action
        self.number = type(self).next_number
        type(self).next_number += 1

class ApiStep(Step):
    pass
steps = [Step("open"), Step("login"), ApiStep("GET /orders"),ApiStep("POST /cart"), Step("logout")]    
print('numbers before the fix → ',[each_step.number for each_step in steps])  
print('ApiStep has its own counter →', 'next_number' in vars(ApiStep))
      