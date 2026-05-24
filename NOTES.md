# Notes

## Prompting techniques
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


## MCP
### Resources
- Resources are a core primitive in the Model Context Protocol (MCP) that allow servers to expose data and content that can be read by clients and used as context for LLM interactions.
- Resources are designed to be application-controlled, meaning that the client application can decide how and when they should be used. Different MCP clients may handle resources differently. For example:

  - Claude Desktop currently requires users to explicitly select resources before they can be used
  - Other clients might automatically select resources based on heuristics
  - Some implementations may even allow the AI model itself to determine which resources to use

Server authors should be prepared to handle any of these interaction patterns when implementing resource support. In order to expose data to models automatically, server authors should use a model-controlled primitive such as Tools.