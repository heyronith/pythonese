# 🐍 7-Day Python Fluency Bootcamp
### From Novice → Strong Python Programmer

> **Philosophy**: Python is a language. We will learn it like one — vocabulary, grammar, sentences, paragraphs, essays, and full conversations. By Day 7, you will read, write, debug, and *think* in Python.

---

## 🗺️ Big Picture: What Each Day Builds

| Day | Theme | What You're Learning to Do |
|-----|-------|----------------------------|
| 0 | **Before You Speak** | Symbols, brackets, `#`, quotes, types, keywords |
| 1 | **The Alphabet & Words** | Syntax, variables, types, operators |
| 2 | **Sentences & Paragraphs** | Control flow, functions, scope |
| 3 | **Organizing Thoughts** | Data structures — lists, dicts, sets, tuples |
| 4 | **Writing Chapters** | OOP — classes, objects, methods, inheritance |
| 5 | **Advanced Vocabulary** | Comprehensions, decorators, generators, context managers |
| 6 | **Real Conversations** | File I/O, exceptions, modules, APIs, testing |
| 7 | **Becoming Fluent** | A complete project + debugging + code review + next steps |

---

## 📅 DAY 1 — The Alphabet & Words
### Theme: *"Learning what Python says, and how it says it"*

**Core Skills:**
- Reading Python literally, line by line
- Understanding types: `int`, `float`, `str`, `bool`, `None`
- Variables as labeled boxes
- Python's indentation grammar
- Arithmetic, comparison, and logical operators
- `print()`, `input()`, `type()`, `len()`
- String methods: `.upper()`, `.lower()`, `.strip()`, `.replace()`, `.split()`
- f-strings for formatting

**Mental Model for Today:**
> A variable is a sticky label on a box. The box holds a value. Python lets you look inside, change what's inside, or move the label.

**Daily Project:** A smart greeting program that asks your name, age, and favorite number — then tells you something interesting back using math and strings.

**Milestones:**
- [ ] Can explain what `name = "Ronny"` is "saying"
- [ ] Can write f-strings without looking it up
- [ ] Can use 5 string methods from memory
- [ ] Can explain why `"5" + 5` fails and how to fix it

---

## 📅 DAY 2 — Sentences & Paragraphs
### Theme: *"Giving Python the ability to make decisions and repeat itself"*

**Core Skills:**
- `if / elif / else` — conditional logic
- `while` loops — repeating until a condition is false
- `for` loops — iterating over a sequence
- `range()` — generating number sequences
- Functions: `def`, parameters, return values
- Scope: local vs global
- `*args` and `**kwargs` (introduction)
- Docstrings: what they are and why they matter

**Mental Model for Today:**
> A function is a recipe. You name it, list what ingredients it needs (parameters), describe the steps (body), and say what it produces (return). Once written, you can use it forever.

**Daily Project:** A number-guessing game. The computer picks a secret number. You loop until the user guesses it, giving "too high" or "too low" hints. Track the number of attempts and give a score.

**Milestones:**
- [ ] Can write a function with 3 parameters and a return value
- [ ] Can explain the difference between `while` and `for`
- [ ] Understands what scope means without Googling it
- [ ] Can read a function and describe what it "says" in plain English

---

## 📅 DAY 3 — Organizing Thoughts
### Theme: *"Python's containers — the way you store and organize many things"*

**Core Skills:**
- **Lists** — ordered, mutable: `append`, `pop`, `sort`, `slice`, `index`
- **Tuples** — ordered, immutable: when and why to use them
- **Dictionaries** — key-value pairs: `get`, `keys`, `values`, `items`, `.update()`
- **Sets** — unordered, unique values: union, intersection, difference
- Nested structures: lists of dicts, dicts of lists
- Iterating over each structure
- Unpacking: `a, b = (1, 2)`
- The `in` keyword and membership testing

**Mental Model for Today:**
> A list is a numbered shelf. A dict is a filing cabinet with labeled folders. A set is a bag — order doesn't matter, duplicates are ignored. A tuple is a sealed envelope — once written, it doesn't change.

**Daily Project:** A simple contact book. Store contacts as a list of dictionaries. Let the user add, search, update, and delete contacts. Print them in a formatted table.

**Milestones:**
- [ ] Can choose the right structure for any problem
- [ ] Can iterate over a dict using `.items()`
- [ ] Can nest lists and dicts and access inner values
- [ ] Can explain why tuples exist when lists already do

---

## 📅 DAY 4 — Writing Chapters
### Theme: *"OOP — bundling data and behavior into objects"*

**Core Skills:**
- What a class is and why it exists
- `__init__`: the constructor
- `self`: the object talking about itself
- Instance attributes vs class attributes
- Instance methods
- `__str__` and `__repr__`
- Inheritance: extending a class
- `super()`: calling the parent
- Encapsulation (basic): what to expose and what to hide
- Polymorphism (basic): same method name, different behavior

**Mental Model for Today:**
> A class is a blueprint. An object is the building made from it. Every house from the same blueprint has the same structure — but different colors, different names on the door, different people inside.

**Daily Project:** A bank account system. Create a `BankAccount` class with deposit, withdraw, and balance methods. Then create a `SavingsAccount` that inherits from it and adds interest logic. Then create a `PremiumAccount` that adds VIP benefits.

**Milestones:**
- [ ] Can write a class from scratch without help
- [ ] Can explain `self` to someone else in plain English
- [ ] Can use inheritance to avoid repeating code
- [ ] Can override a method and explain why that's powerful

---

## 📅 DAY 5 — Advanced Vocabulary
### Theme: *"The idioms of Python — how fluent developers actually write it"*

**Core Skills:**
- **List comprehensions**: `[x*2 for x in items if x > 0]`
- **Dict comprehensions**: `{k: v for k, v in pairs}`
- **Generator expressions**: lazy evaluation, memory efficiency
- **Lambda functions**: anonymous one-liners
- **`map()`, `filter()`, `zip()`, `enumerate()`**
- **Decorators**: wrapping functions with extra behavior
- **Context managers**: `with` statements, `__enter__`/`__exit__`
- **`*args` and `**kwargs`**: revisited deeply

**Mental Model for Today:**
> Comprehensions are Python's shorthand. Instead of saying "make an empty list, loop through this, and append each item," you say it all in one breath. Decorators are like putting a frame around a picture — the picture stays the same, but it looks and behaves differently.

**Daily Project:** A mini data pipeline. Read a list of raw sales records (dicts), clean them with comprehensions, filter bad data, compute stats with generators, and log every operation with a decorator.

**Milestones:**
- [ ] Can convert a `for` loop into a comprehension
- [ ] Can write a decorator from scratch
- [ ] Understands generators vs lists (and when each matters)
- [ ] Can use `zip()` and `enumerate()` fluently

---

## 📅 DAY 6 — Real Conversations
### Theme: *"Python talking to the outside world"*

**Core Skills:**
- **File I/O**: reading and writing `.txt` and `.json` files
- **Exception handling**: `try / except / else / finally`
- Custom exceptions: `class MyError(Exception)`
- **Modules**: importing standard library (`os`, `sys`, `datetime`, `math`, `random`, `collections`)
- **Packages**: what `__init__.py` means, how packages work
- **`pathlib`**: the modern way to handle file paths
- **External APIs**: using `requests` to fetch data from the web
- **Basic testing**: `assert`, `unittest`, writing your first test

**Mental Model for Today:**
> Exception handling is Python's way of saying "try this, but have a plan if it breaks." A try/except block is a safety net under a trapeze artist. The artist still performs — but if they fall, they're caught cleanly.

**Daily Project:** A weather journal app. Fetch live weather for a city using an API, save results to a JSON file, load and display history, and raise a custom error if the city is not found. Add 3 unit tests.

**Milestones:**
- [ ] Can read and write JSON files cleanly
- [ ] Can handle specific exceptions without catching everything blindly
- [ ] Can write a test that catches a real bug
- [ ] Can import from the standard library and use it confidently

---

## 📅 DAY 7 — Becoming Fluent
### Theme: *"Putting it all together into a real project — and reviewing like a senior developer"*

**Core Skills:**
- Project structure: how real Python projects are organized
- Virtual environments: `venv`, `pip`, `requirements.txt`
- `argparse`: command-line interfaces
- `logging` module: professional-grade logs
- Type hints: `def greet(name: str) -> str:`
- Reading and fixing someone else's bad code (code review exercise)
- Debugging practice: intentionally broken programs → diagnose and fix
- Pythonic refactoring: turning messy code into clean code

**Daily Project (Capstone):** A **CLI Task Manager** with:
- Add, list, complete, and delete tasks
- Tasks saved and loaded from a JSON file
- Custom exceptions for invalid input
- Logging to a file
- Type hints throughout
- At least 5 unit tests
- Clean class-based structure

**Milestones:**
- [ ] Can structure a real Python project correctly
- [ ] Can explain any part of the project like a senior dev
- [ ] Can read unfamiliar Python code and describe what it says
- [ ] Can fix 3 buggy programs in under 10 minutes each

---

## 🔁 Daily Rhythm (Every Single Day)

```
Morning Session (30-60 min)
  ├── Review yesterday's concepts (5 min)
  ├── Read today's concept + examples (15 min)
  └── Follow along with small examples (10-30 min)

Core Session (60-90 min)
  ├── Build today's daily project step by step
  ├── Each feature is a new lesson
  └── Debug anything that breaks (this is the real learning)

Evening Review (15 min)
  ├── Explain what you learned out loud (or in writing)
  ├── Write 3 things you could explain to someone else
  └── Preview tomorrow's topic for 5 min
```

---

## 🧠 The Fluency Test (End of Day 7)

You are fluent if you can:

1. **Read** — Pick up any unfamiliar Python file and explain what it does in plain English within 5 minutes.
2. **Write** — Given a problem description, write clean, working Python from scratch without looking up basic syntax.
3. **Debug** — Given a broken program and its error, identify the cause and fix it without panic.
4. **Explain** — Teach any Day 1–6 concept to an imaginary beginner clearly and accurately.
5. **Design** — Decide when to use a class vs a function, a list vs a dict, a loop vs a comprehension.

---

## 📦 Tools & Setup You Need Today

```bash
# Make sure these are ready before Day 1
python3 --version        # Should be 3.10 or higher
pip install requests     # For Day 6 API work
# Use VS Code or any editor with Python extension
```

---

## 🚀 What Comes After Day 7

Once you finish this bootcamp, you are ready for:

| Track | Topics |
|-------|--------|
| **Web Dev** | FastAPI, Flask, Django |
| **Data Science** | NumPy, Pandas, Matplotlib, scikit-learn |
| **Automation** | Selenium, BeautifulSoup, scheduling |
| **Systems** | async/await, threading, multiprocessing |
| **Packaging** | Building CLI tools, PyPI packages |

---

> **Remember**: Fluency doesn't come from reading. It comes from writing, breaking things, fixing them, and writing again. Every bug you hit is a lesson your brain will remember longer than any explanation I give you.

**Day 1 starts when you say: "Ready."**
