 **“10分钟理解模型”**

---

# 一张图理解 JSON Schema + Pydantic

```
          ┌──────────────────────┐
          │        LLM输出        │
          │                      │
          │  {                   │
          │   "people":[        │
          │     {"name":"LiSi"} │
          │   ]                 │
          │  }                  │
          └─────────┬────────────┘
                    │
                    │ JSON
                    ▼
         ┌──────────────────────┐
         │      JSON Schema     │
         │                      │
         │ 描述JSON应该长什么样 │
         │                      │
         │ name:string         │
         │ telephone:string    │
         │ date:string         │
         └─────────┬────────────┘
                    │
                    │ Python实现
                    ▼
         ┌──────────────────────┐
         │       Pydantic       │
         │                      │
         │ class Person:        │
         │   name:str           │
         │   telephone:str      │
         │   date:str           │
         │                      │
         │ 自动校验JSON合法性   │
         └──────────────────────┘
```

---

# 一句话理解三者关系

### JSON

是 **数据**

```
{
 "name":"LiSi"
}
```

---

### JSON Schema

是 **数据的说明书**

```
name 必须是 string
telephone 必须存在
```

---

### Pydantic

是 **Python版本的说明书 + 自动检查器**

```python
class Person(BaseModel):
    name:str
    telephone:str
```

如果 JSON 不符合：

```
ValidationError
```

---

# 最直观对比

| 概念          | 作用   | 形态                |
| ----------- | ---- | ----------------- |
| JSON        | 数据   | `{"name":"LiSi"}` |
| JSON Schema | 数据规则 | JSON描述            |
| Pydantic    | 数据规则 | Python类           |

---

# 用一个现实比喻

想象机场登机。

### JSON

就是 **乘客**

```
张三
护照
机票
```

---

### JSON Schema

是 **登机规则**

```
必须有：
姓名
护照号
机票
```

---

### Pydantic

是 **登机口安检**

检查：

```
有没有护照
有没有机票
名字是否存在
```

不符合：

```
禁止登机
```

---

# 在 LLM Agent 里的真实作用

流程是这样的：

```
用户输入
    │
    ▼
LLM生成JSON
    │
    ▼
Pydantic校验
    │
 ┌──┴──┐
 │     │
合法   不合法
 │     │
继续   重新生成
```

这一步叫：

**结构化输出校验**

---

# 为什么 Agent 必须用 Pydantic

因为 LLM 有时候会输出：

```
{
 "name":"LiSi",
 "tel":"123"
}
```

而不是：

```
telephone
```

Pydantic 会直接报错：

```
ValidationError
telephone missing
```

这时程序就可以：

```
retry
```

这就是 **Agent 的稳定性来源**。

---

# 你现在只需要记住 3 件事

### 1️⃣ JSON 是数据

```
{"name":"LiSi"}
```

---

### 2️⃣ Schema 是规则

```
name must be string
```

---

### 3️⃣ Pydantic 是 Python 校验器

```python
Person(**data)
```

---

# Day3 的最终目标

你只需要能写出这个结构：

```python
class Person(BaseModel):
    name:str
    telephone:str
    date:str
```

然后：

```python
Person(**data)
```

如果 JSON 不合法：

```
ValidationError
```

这就算掌握了。

---

# 给你一个小练习（5分钟）

写一个 Pydantic：

目标 JSON：

```
{
 "users":[
   {"name":"Alice","email":"a@gmail.com"}
 ]
}
```

请写：

```
class User(...)
class Users(...)
```

 **“LLM + JSON Schema + Pydantic 的完整工程结构图”**
 很好，这张图其实是 **整个 Agent 工程的核心骨架**。
如果你把这张结构图理解透了，后面学：

* Function Calling
* Structured Output
* Streaming
* Agent

都会非常自然。

我给你一个 **工程视角的结构图**。

---

# LLM + JSON Schema + Pydantic 完整工程结构图

```text
                用户输入
                    │
                    ▼
        ┌─────────────────────────┐
        │        Prompt层          │
        │                         │
        │  system prompt         │
        │  user prompt           │
        │  输出结构说明           │
        └──────────┬──────────────┘
                   │
                   ▼
        ┌─────────────────────────┐
        │         LLM              │
        │                         │
        │  gpt-4.1 / gpt-4o      │
        │                         │
        │  生成 JSON              │
        └──────────┬──────────────┘
                   │
                   ▼
        ┌─────────────────────────┐
        │      JSON Schema         │
        │                         │
        │ 定义 JSON 应该长什么样   │
        │                         │
        │ type                    │
        │ properties              │
        │ required                │
        └──────────┬──────────────┘
                   │
                   ▼
        ┌─────────────────────────┐
        │        JSON数据          │
        │                         │
        │ {"people":[...]}        │
        └──────────┬──────────────┘
                   │
                   ▼
        ┌─────────────────────────┐
        │        Pydantic          │
        │                         │
        │ Python数据模型           │
        │                         │
        │ class Person            │
        │ class People            │
        │                         │
        │ 自动校验                 │
        └──────────┬──────────────┘
                   │
            ┌──────┴──────┐
            │             │
            ▼             ▼
       校验成功        校验失败
            │             │
            ▼             ▼
      程序继续       重新调用LLM
```

---

# 每一层在工程中的真实职责

## 1️⃣ Prompt 层

作用：

> 告诉模型要做什么任务

示例：

```text
Extract all people information from the text.
Return JSON:
{
 "people":[
   {"name":"","telephone":"","date":""}
 ]
}
```

---

## 2️⃣ LLM 层

模型负责：

```text
理解文本
提取信息
生成JSON
```

输出：

```json
{
 "people":[
   {
    "name":"LiSi",
    "telephone":"123-456-7890",
    "date":"2024-03-12"
   }
 ]
}
```

---

# 3️⃣ JSON Schema 层

作用：

> 规定 JSON 结构

例如：

```json
{
 "type":"object",
 "properties":{
  "people":{
   "type":"array"
  }
 }
}
```

这是 **结构约束**。

---

# 4️⃣ JSON 数据层

这是模型生成的数据。

程序会：

```python
data = json.loads(response.output_text)
```

---

# 5️⃣ Pydantic 层

Pydantic做两件事：

### 数据验证

```python
People(**data)
```

如果字段缺失：

```text
ValidationError
telephone required
```

---

### 类型转换

例如：

```json
{
 "date":"2024-03-12"
}
```

可以自动转换为：

```python
datetime
```

---

# 一个完整代码工程结构

真实项目通常这样写：

```text
project
│
├── main.py
├── llm_client.py
├── schemas.py
├── prompts.py
└── extractor.py
```

---

## schemas.py

```python
from pydantic import BaseModel
from typing import List

class Person(BaseModel):
    name: str
    telephone: str
    date: str

class People(BaseModel):
    people: List[Person]
```

---

## prompts.py

```python
EXTRACT_PROMPT = """
Extract people info.

Return JSON:
{
 "people":[
   {"name":"","telephone":"","date":""}
 ]
}
"""
```

---

## llm_client.py

```python
client.responses.create(...)
```

---

## extractor.py

```python
data = json.loads(response.output_text)
people = People(**data)
```

---

# Agent 工程最终会变成这样

```text
User
 │
 ▼
Prompt
 │
 ▼
LLM
 │
 ▼
JSON
 │
 ▼
Pydantic
 │
 ▼
Tool / Function
 │
 ▼
Agent决策
```

这就是 **LLM Agent 的基础流水线**。

---

# 最关键的一句话总结

整个系统其实就是：

```text
LLM负责生成数据
Schema负责规定结构
Pydantic负责校验数据
```

---

# 为什么这个结构很重要

因为未来你会学：

### Function Calling

本质就是：

```text
JSON Schema
```

---

### Agent

本质就是：

```text
LLM + Tool + Structured Output
```

---


**「10 行代码理解 Agent 核心循环」**
很好，这个“10 行代码版 Agent”是很多人突然理解 Agent 的关键时刻。
我先给你 **最核心的 10 行逻辑版本**（忽略细节，只保留本质）。

---

# 10 行代码理解 Agent 核心循环

```python
while True:

    response = llm(prompt, tools)

    action = parse_json(response)

    if action["type"] == "tool_call":
        result = run_tool(action)
        prompt += result

    if action["type"] == "final_answer":
        print(action["answer"])
        break
```

这 10 行代码就是 **90% Agent 的核心逻辑**。

---

# 逐行解释（非常重要）

## 第1行

```python
while True:
```

Agent 会 **不断循环思考**。

这就是 ReAct 思想：

```text
Think → Act → Observe → Think
```

---

## 第3行

```python
response = llm(prompt, tools)
```

把当前状态交给 LLM。

模型会决定：

* 直接回答
* 调用工具

---

## 第5行

```python
action = parse_json(response)
```

解析模型输出。

模型通常返回：

```json
{
 "type":"tool_call",
 "tool":"search",
 "query":"weather in Tokyo"
}
```

或者：

```json
{
 "type":"final_answer",
 "answer":"Tokyo weather is 25°C"
}
```

---

## 第7行

```python
if action["type"] == "tool_call":
```

如果模型决定调用工具。

---

## 第8行

```python
result = run_tool(action)
```

执行真实代码，例如：

```python
search_weather()
database_query()
calculator()
```

---

## 第9行

```python
prompt += result
```

把工具结果 **反馈给模型**。

模型看到：

```text
Tool result:
Tokyo temperature is 25°C
```

然后继续思考。

---

## 第11行

```python
if action["type"] == "final_answer":
```

如果模型认为任务完成。

---

## 第12行

```python
break
```

Agent 结束。

---

# Agent 的真实流程图

```text
User Question
      │
      ▼
   LLM 思考
      │
      ▼
是否调用工具？
   │        │
   │        ▼
   │     调用工具
   │        │
   │        ▼
   │   返回工具结果
   │        │
   └────────┘
      │
      ▼
   LLM总结
      │
      ▼
 Final Answer
```

---

# 一个真实例子

用户问：

```text
东京天气是多少？
```

---

### 第一次 LLM 输出

```json
{
 "type":"tool_call",
 "tool":"weather_api",
 "city":"Tokyo"
}
```

---

### Agent 调用工具

```python
weather_api("Tokyo")
```

返回：

```text
25°C
```

---

### 第二次 LLM 输出

```json
{
 "type":"final_answer",
 "answer":"东京现在是25°C"
}
```

Agent 结束。

---

# 为什么 Day1~Day3 很重要

因为 Agent 依赖三件事：

| 能力     | 来源   |
| ------ | ---- |
| Prompt | Day2 |
| JSON结构 | Day2 |
| 数据校验   | Day3 |

没有这些：

Agent 会崩。

---

# 真正的 Agent 结构（扩展版）

真实工程会变成：

```python
while True:

    response = llm(prompt)

    action = parse_json(response)

    validate(action)

    if tool_call:
        result = run_tool()

    memory.append(result)

    if done:
        break
```

---

# 你刚学的知识放在这里

```text
LLM输出
   │
   ▼
JSON
   │
   ▼
Pydantic校验
   │
   ▼
工具调用
```

这就是你刚学的：

```
JSON Schema
Pydantic
```

---

# 一句话总结 Agent

```text
Agent = LLM + Tools + Loop
```

---

# 一个很多人不知道的事实

**LangChain / AutoGPT / CrewAI**

本质也只是：

```python
while True:
```

这一个循环。

---

如果你愿意，我可以给你一个 **“20 行可运行的最小 Agent”**。
它会：

* 调用天气工具
* 自动循环
* 返回最终答案

这是很多人第一次真正写 Agent 的代码。

