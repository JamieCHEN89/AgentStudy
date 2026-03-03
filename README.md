# Week 1: Environment + Basic API (Laying the Foundation)

## Day 1: Environment Setup (30 minutes)

* Install Python and VS Code
* Create a virtual environment
* Install: `openai`, `python-dotenv`
* Write your first API call (non-streaming)

**Practice:** Call the model to answer a question and print the result.

---

## Day 2: Prompt Engineering + Structured Output (60 minutes)

* Learn system prompts and user prompts
* Make the model output **fixed JSON format**
* Learn basic JSON parsing

**Practice:** Write an “information extraction” script that outputs fixed JSON.

---

## Day 3: JSON Schema Basics (60 minutes)

* Understand `type`, `properties`, `required`
* Write a simple user information schema
* Define structure using Pydantic

**Practice:** Model output → Validate with Pydantic.

---

## Day 4: Streaming Basics (60 minutes)

* Enable `stream=True`
* Receive and print tokens incrementally
* Understand chunk structure

**Practice:** Create a “typewriter effect” console chat.

---

## Day 5: Streaming + Simple Content Assembly (60 minutes)

* Concatenate streaming content
* Detect completion
* Handle exceptions

**Practice:** Build a complete streaming Q&A tool.

---

## Day 6: Weekly Review + Code Refactoring (40 minutes)

* Organize the first 5 days of code into templates
* Write your own `stream_chat()` function

---

# Week 2: Function Calling (Core Skill)

## Day 7: Function Calling Principles (60 minutes)

* Understand: the model **decides whether to call a tool**
* Learn how to write the `functions` parameter

**Practice:** Define a “check weather” function and let the model call it.

---

## Day 8: Complete Function Calling Flow (60 minutes)

Process:
User question → Model decision → Execute function → Return result → Model answers

**Practice:** Build a runnable single-tool example.

---

## Day 9: Multi-Tool Function Calling (60 minutes)

* Define 2–3 tools
* Let the model choose autonomously

**Practice:** Build a simple assistant prototype.

---

## Day 10: Streaming + Function Calling (60 minutes)

Focus: **Detect function calls during streaming**

**Practice:** Output text while checking whether a tool should be called.

---

## Day 11: Streaming Function Argument Parsing (60 minutes)

* Receive argument fragments
* Assemble JSON
* Learn error tolerance

**Practice:** Parse function arguments in real time.

---

## Day 12: Review — Streaming + FC Template Packaging (40 minutes)

* Wrap into a class
* Make it reusable

---

# Week 3: Structured Output + Pydantic (Engineering Level)

## Day 13: Pydantic Basics (60 minutes)

* Define data structures
* Automatic validation

**Practice:** Replace previous JSON handling with Pydantic.

---

## Day 14: JSON Schema ↔ Pydantic (60 minutes)

* Understand the “Instructor” approach
* Force model output to comply with structure

---

## Day 15: Structured Output + Streaming (60 minutes)

* Stream JSON generation
* Parse in real time

**Practice:** Stream table data / lists.

---

## Day 16: Error Handling & Retry (60 minutes)

* JSON parsing failure
* Model not following format
* Automatic retry

---

## Day 17: Logging & Debugging (40 minutes)

* Log requests, responses, errors
* Make Agent debugging easier

---

## Day 18: Mini Project — Information Extraction Tool (60 minutes)

Input text → Output structured JSON (name, phone, date, etc.)

---

# Week 4: LLM Agent Fundamentals (What You Really Want to Learn)

## Day 19: What Is an Agent? (30 minutes)

* ReAct pattern: Think → Act → Observe
* Build the simplest Agent manually (no heavy framework)

---

## Day 20: Handwritten Single-Step Agent (60 minutes)

* Think
* Call tool
* Organize result

---

## Day 21: Handwritten Multi-Step Loop Agent (60 minutes)

* `while` loop
* Stopping conditions
* Maximum N steps

**Practice:** Let it autonomously search, calculate, and answer.

---

## Day 22: Agent + Streaming Output (60 minutes)

* Stream reasoning process
* Display tool calls in real time
* Stream final result

---

## Day 23: Agent State Management (60 minutes)

* Manage message history
* Context truncation

---

## Day 24: Weekly Review — Agent Template (40 minutes)

* Wrap into a `BasicAgent` class

---

# Week 5: Advanced Streaming + Incremental Parsing (Your Key Focus)

## Day 25: Incremental JSON Parsing Principles (60 minutes)

* Parse while generating
* Don’t wait for complete JSON

---

## Day 26: Implement Simple Incremental Parsing (60 minutes)

* Handle partial JSON
* Capture usable fields

---

## Day 27: Streaming Function Argument Parsing (60 minutes)

* Extract parameters like city, date, id in real time
* Validate early

---

## Day 28: Streaming + Structured Output + Tool Calling (60 minutes)

Three-in-one:

* Streaming
* Structured output
* Tool calling

---

## Day 29: Error Recovery Mechanism (60 minutes)

* Fix broken format automatically
* Pull model back if it outputs nonsense

---

## Day 30: Reinforcement — Streaming Parser Utility Class (40 minutes)

* Write a `StreamParser` utility class

---

# Week 6: Light Use of LangChain / Frameworks (Not Too Deep)

## Day 31: Core Ideas of LangChain (30 minutes)

* Chain
* PromptTemplate
* OutputParser

---

## Day 32: LangChain Streaming (60 minutes)

* Implement streaming with callbacks

---

## Day 33: LangChain Structured Output (60 minutes)

* PydanticOutputParser

---

## Day 34: LangChain Tool Calling (60 minutes)

* `@tool` decorator

---

## Day 35: LangChain Simple Agent (60 minutes)

* Quickly build with framework

---

## Day 36: Comparison — Manual vs Framework (40 minutes)

* Know when to use framework vs handwritten

---

# Week 7: Advanced AI Agent (Close to Real Projects)

## Day 37: Multi-Tool Planning Ability (60 minutes)

* Let Agent decide what to check first, what to compute next

---

## Day 38: Memory & Long-Term Dialogue (60 minutes)

* Short-term memory
* Summary memory

---

## Day 39: Agent Result Formatting (60 minutes)

* Output tables, lists, structured content

---

## Day 40: Streaming Reasoning + Tool Display (60 minutes)

* Real-time reasoning visible in frontend or console

---

## Day 41: Configurable Tool System (60 minutes)

* Plug-and-play tools
* Easy feature expansion

---

## Day 42: Code Refactoring (40 minutes)

* Clear structure
* Maintainable

---

# Week 8: Full Project Deployment + Review (Graduation)

## Day 43–48: Complete Project (60–90 minutes per day)

Build a **portfolio-ready project**:

### Recommended Project:

**AI Intelligent Assistant (Streaming + Structured Output + Tool Calling)**

Features:

* Streaming typewriter output
* Information extraction (structured JSON)
* Multi-tool autonomous calling
* Real-time function argument parsing
* Automatic error recovery
* Console demonstration

You will gain:

* A **presentable engineering project**
* A **reusable LLM development template**
* A full understanding of the sentence you asked at the beginning:

> You can use streaming to process model responses or function call arguments as they are being generated, and parse them as structured data.

---

## Day 49: Review all knowledge points

## Day 50–56: Free reinforcement / Fill knowledge gaps