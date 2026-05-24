# Notes

## Models
### Picking a model
- Opus = highest intelligence, slowest, most expensive. Use for complex reasoning, planning, multi-step tasks
- Sonnet = balanced intelligence/speed/cost. Strong coder. Default for most practical use cases
- Haiku = fastest and cheapest. No deep reasoning. Use for real-time UX or high-volume processing
- Common pattern = mix models in the same app per-task, don't lock to a single one

## Prompting techniques
### Being clear and direct
- First line of the prompt is the most important
- Start with an action verb + a clear task + expected output specs

E.g
```
Generate a one-day meal plan for an athlete that meets their dietary restrictions.
```

### General guidelines vs Steps
#### General guidelines
- Use general guidelines for most of the prompts

E.g
```
Guidelines:
1. Include accurate daily calorie amount
2. Show protein, fat, and carb amounts
3. Specify when to each meal
4. Use only foods that fit restrictions
5. List all portion sizes in grams
6. Keep budget-friendly if mentioned
```

#### Steps
- When asking a more complex task, decision-making or anytime you want to consider a "wider" view

E.g
```
Follow these steps:
1. Calculate daily calories needed
2. Figure out protein, fat, carb amounts
3. Plan meal timing around workouts
4. Choose foods that fit restrictions
5. Set portion sizes in grams
6. Adjust for budget if needed
```

### Provide structure with XML tags
- Use XML tags to structure content/context in the prompt
- Serves as delimiter for the model
- Gives more context of the nature of the content in the tags

E.g
```
Here are the last 20 pages of our sales records:
<sales_records>
    {sales_records}
</sales_records>
```

E.g 
```
Debug my code below using the provided documentation.

<my_code>
    {code}
</my_code>

<docs>
    {documentation}
</docs>
```

### Provide Examples
- Useful for capturing corner cases or complex output formats
- "One-shot": Provide a single example
- "Multi-shot": Provide multiple examples
- Highly recommended combining with XML tags for clarity

E.g
```
<sample_input>
    Great game tonight!
</sample_input>
<ideal_output>
    Positive
</ideal_output>

Be especially careful with sarcasm, as it can be tricky to detect. For example:
<sample_input>
    Oh yeah, I really needed a flight delay tonight! Excelent!
</sample_input>
<ideal_output>
    Negative
</ideal_output>
```

- Place examples after the main instructions/guidelines
- Reuse your best evaluation runs as examples
- For corner cases, add a one-liner explaining why the output is the ideal one

### Pre-filling assistant messages
- Append an assistant message at the end of the conversation to steer Claude's continuation
- Claude resumes generation from the exact end of your pre-fill (no whitespace added)

E.g
```
messages = [
    {"role": "user", "content": "Why is coffee better than tea?"},
    {"role": "assistant", "content": "Coffee is better because"},
]
```

### Stop sequences
- Force Claude to stop generation when a specific string is produced
- The stop string itself is NOT included in the output

E.g
```
client.messages.create(
    ...,
    stop_sequences=["```"],
)
```

### Structured output
- Combine pre-fill + stop sequence to get raw structured data without Claude's commentary
- Pre-fill with the opening delimiter, stop on the closing one

E.g
```
messages = [
    {"role": "user", "content": "Give me a JSON array of 5 fruits."},
    {"role": "assistant", "content": "```json"},
]
stop_sequences = ["```"]
```

- Works for any structured format (JSON, Python, regex, lists)
- For higher reliability, prefer tools-for-structured-data over pre-fill (see Tool using)

## Temperature
- Range 0 to 1, controls randomness in token selection
- Low (~0) = data extraction, classification, factual tasks where consistency matters
- High (~1) = brainstorming, creative writing, marketing copy
- Higher doesn't guarantee different output, just shifts the probability distribution

## Prompt evaluation
### Workflow
1. Write initial prompt
2. Build a test dataset (hand-written or LLM-generated, can start with ~3 cases)
3. Interpolate each input into the prompt
4. Run through Claude, collect outputs
5. Grade responses (code, model, or human grader)
6. Iterate

### Grader types
- Code grader = programmatic check (JSON parses, regex compiles, length, etc.). Cheap and deterministic
- Model grader = another LLM call scoring quality/instructions-following. Flexible but inconsistent
- Human grader = most flexible, slowest and most tedious

### Model grader tips
- Ask for strengths/weaknesses/reasoning + score, not just the score (avoids default middling scores)
- Use JSON output (pre-fill + stop sequence) so scores are parseable

## Tool using
### Best practices
- Use well-named, descriptive arguments
- Validate the inputs, raising an error if they fail validation
- Returning meaningful errors - Claude will rey to call to use your function a second time

E.g
```python
def get_weather(location):
  if not location or location.trip() == "":
    raise ValueError("Location must be a non-empty string")
  
  url = "https://api.fakeweather.com/get?location=" + location
  response = requests.get(url)
  response.raise_for_status()
  
  return response.json()
```

### Forcing tool calls
- Use `tool_choice={"type": "tool", "name": "your_tool"}` to guarantee Claude calls a specific tool
- Useful when extracting structured data via tools

### Batch tool for parallel calls
- Claude rarely emits multiple tool-use blocks in one message on its own
- Define a `batch` tool that takes a list of invocations (each = tool name + arguments)
- Server iterates the list and runs each tool, returning combined results
- Single request/response instead of N sequential round-trips

### Tools for structured data
- Alternative to pre-fill + stop sequence for getting JSON
- Define a tool whose `input_schema` IS your target data shape
- Force the call with `tool_choice`
- Read the structured data from `response.content[0].input` (no tool result needed)
- More reliable than pre-fill, more setup. Use for complex/critical extractions

### Multi-turn tool conversations
- Claude doesn't store messages — you must send the full history every request
- Loop pattern: call Claude → if `stop_reason == "tool_use"`, run tools → append results as a user message → repeat
- Each tool_use block gets its own tool_result block, matched by `tool_use_id`
- Wrap tool execution in try/except, return errors with `is_error=true` so Claude can self-correct

### Fine-grained tool calling
- By default, the API buffers tool argument chunks until each top-level key/value is validated
- `fine_grained: true` disables validation and streams raw chunks immediately
- Faster UI updates, but you must handle invalid JSON client-side

## Rag and Agentic search
### Cosine similarity
- A common method for measuring similarity between two vectors (e.g., text embeddings)
- Values range from -1 to 1, where 1 means identical, 0 means orthogonal (no similarity), and -1 means opposite
- Calculated as the dot product of the two vectors divided by the product of their magnitudes
- Cosine Distance is different (vector DBs), calculated as `1 - cosine similarity`, so it ranges from 0 (identical) to 2 (opposite)

### Lexical search: BM25
- A ranking function used by search engines to estimate the relevance of documents to a given search query
- BM25 = Best Matching 25, the 25th iteration of the Okapi BM family of ranking functions
- Based on the term frequency (TF) and inverse document frequency (IDF) of the query terms in the documents

### Chunking strategies
- Size-based = equal-length strings. Easiest, most common. Use overlap to preserve cut-off context
- Structure-based = split on headers/sections. Best for markdown/HTML where structure is guaranteed
- Semantic-based = group sentences by similarity. Most accurate, most complex
- No universal best — pick based on document guarantees

### Hybrid search (Reciprocal Rank Fusion)
- Run semantic (vector) and lexical (BM25) searches in parallel
- Merge with RRF: `score = sum(1 / (rank + 1))` across each method
- Catches cases where one method misses (exact term matches vs semantic meaning)
- Wrap both indexes behind a single `Retriever` with `search()` / `add_document()` API

### Reranking
- Post-processing step: pass the merged candidates to an LLM with the original query
- LLM returns the candidates reordered by relevance (use doc IDs, not full text, for efficiency)
- Improves accuracy at the cost of an extra LLM call
- Helps when initial retrieval misses nuanced query intent (e.g., "ENG team" vs "engineering team")

### Contextual retrieval
- Before embedding, prepend each chunk with LLM-generated context about its place in the source document
- Solves the "lost context" problem when chunks lose their relationship to the larger doc
- For large source docs, include only starter chunks + chunks immediately before the target

## Prompt caching
### Why
- Reuses Claude's input-processing work across requests
- Significant speed + cost savings for repeated tool schemas, system prompts, or message prefixes

### Rules
- Cache duration = 1 hour max
- Minimum 1024 tokens to be cacheable
- Max 4 breakpoints per request
- Content order: `tools → system → messages`
- Cache scope = everything up to AND including the breakpoint
- Any change before a breakpoint invalidates that cache layer
- Requires longhand text-block format (shorthand strings can't take `cache_control`)

E.g
```python
system = [{
    "type": "text",
    "text": "...long system prompt...",
    "cache_control": {"type": "ephemeral"},
}]
```

### Usage signals in response
- `cache_creation_input_tokens` = tokens written on first use
- `cache_read_input_tokens` = tokens retrieved on subsequent hits

## Extended thinking
- Lets Claude reason in a separate thinking block before producing the final response
- Higher accuracy on complex tasks, but you pay for thinking tokens and added latency
- Enable only after prompt engineering hits a ceiling — validate with evals
- `max_tokens` must be greater than `thinking_budget` (min 1024)
- Thinking blocks come with a cryptographic signature — pass them back as-is in follow-ups

## MCP
### Resources
- Resources are a core primitive in the Model Context Protocol (MCP) that allow servers to expose data and content that can be read by clients and used as context for LLM interactions.
- Resources are designed to be application-controlled, meaning that the client application can decide how and when they should be used. Different MCP clients may handle resources differently. For example:

  - Claude Desktop currently requires users to explicitly select resources before they can be used
  - Other clients might automatically select resources based on heuristics
  - Some implementations may even allow the AI model itself to determine which resources to use

Server authors should be prepared to handle any of these interaction patterns when implementing resource support. In order to expose data to models automatically, server authors should use a model-controlled primitive such as Tools.

### Tools vs Resources vs Prompts
- Tools = model-controlled. Claude decides when to call. Use when you want autonomous data fetching or actions
- Resources = application-controlled. The client app decides when to attach. Use for context the user (or app) injects
- Prompts = user-controlled. Pre-tested templates exposed to the user (often as slash commands). Use to encode server-specific expertise

### Prompts
- Defined with `@mcp.prompt` decorator, return a list of messages ready to send to Claude
- Arguments interpolated into the prompt body (e.g. `document_id`)
- Better than relying on users to write good ad-hoc prompts for your server's domain

### Defining tools (Python SDK)
- `@mcp.tool` decorator auto-generates the JSON schema from the Python signature
- Use `Field()` from pydantic for argument descriptions
- Raise `ValueError` on invalid inputs — the message is visible to Claude

### Resource URIs
- Direct = static URI (e.g. `docs://documents`)
- Templated = parameterized URI (e.g. `docs://documents/{doc_id}`) — params auto-passed as kwargs
- Set `mime_type` so the client knows how to parse the result

## Workflows vs Agents
### Decision rule
- Workflow = use when you know the exact steps in advance. More reliable, easier to test
- Agent = use when steps depend on the input and you can't predetermine them. More flexible, harder to test
- Default to workflows. Reach for agents only when flexibility is truly required

### Common workflow patterns
- Chaining = split a complex prompt into a sequence of focused calls. Great when constraint-heavy prompts get violated
- Routing = first call categorizes input, then routes to a specialized pipeline
- Parallelization = decompose into independent subtasks, run in parallel, aggregate results
- Evaluator-optimizer = producer generates output, evaluator scores it, loop until accepted

### Agent design
- Prefer abstract, composable tools (bash, web_fetch, file_write) over hyper-specific ones
- A small set of flexible tools beats a large set of single-purpose ones
- Build environment inspection into the loop = after each action, let the agent observe the new state (screenshot, re-read file, capture logs) before deciding the next move
- Agents should be able to request more info when needed

## Claude Code
### Setup
- `claude` to launch in a project directory
- Run `/init` to scan the codebase and generate `claude.md` (auto-included context for future requests)
- `#` to add notes to memory on the fly
- Memory tiers: project (shared), local, user

### Effective prompting patterns
1. Three-step workflow
   1. Point Claude at the relevant files, have it analyze
   2. Describe the feature, have it plan (no code yet)
   3. Have it implement the plan
2. Test-driven workflow
   1. Provide context
   2. Have it propose tests
   3. Pick the tests you want
   4. Have it write code until tests pass

### Parallelization
- Use git worktrees to isolate parallel Claude instances (avoids file conflicts)
- Automate worktree creation with custom commands in `.claude/commands/*.md` using `$ARGUMENTS`

### MCP integration
- `claude mcp add [server-name] [startup-command]` to wire up an MCP server
- Expands Claude Code's tools at runtime without core changes