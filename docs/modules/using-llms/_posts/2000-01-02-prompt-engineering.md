---
title: Prompt Engineering
---

## Prompt Engineering

Prompt engineering is the practice of designing and optimizing input prompts to get the best possible outputs from Large Language Models.

### What is Prompt Engineering?

Prompt engineering involves:

- **Crafting Instructions**: Writing clear, specific directions
- **Providing Context**: Including relevant background information
- **Structuring Input**: Organizing information effectively
- **Iterating and Refining**: Improving prompts based on results

:bulb: we saw how the **transformer** allows to "soak" the context. 
Therefore, the more relevant and specific context we provide, the better the results.

:arrow_right: Read more about this topic from [OpenAI Prompt Engineering Guide](https://platform.openai.com/docs/guides/prompt-engineering) or the   [Best Practices for OpenAI API](https://help.openai.com/en/articles/6654000-best-practices-for-prompt-engineering-with-the-openai-api) 

### Core Principles

#### Clarity and Specificity

Since the transformers "soaks" context, the more the better. Consider this examples:
* ❌ Poor: "Write about dogs"
* ✅ Better: "Write a 300-word informative article about golden retriever training techniques for new dog owners"

You can add more context like:
* What to focus on
* The style


#### Context Provision
* ❌ Poor: "Translate this"
* ✅ Better: "Translate this marketing email from English to Spanish, maintaining a professional but friendly tone"


#### Task Decomposition

* ❌ Poor: "Analyze this data and give recommendations"
* ✅ Good: "First, summarize the key trends in this sales data. Then, identify the top 3 performance issues. Finally, suggest specific action items for each issue."


### Some useful techniques

#### :one: Role Playing
Assign the AI a specific role or persona:

```
"You are an experienced software engineer.
Review this code and suggest improvements for performance and readability."

"Act as a patient teacher explaining quantum physics to a high school student."
```

#### :two: Few-Shot Learning
Provide examples of desired input-output pairs:

```
Classify these emails as spam or not spam:

Email: "Congratulations! You've won $1,000,000!"
Classification: Spam

Email: "Meeting moved to 3 PM tomorrow"
Classification: Not Spam

Email: "Click here for amazing weight loss secrets!"
Classification: Probably Spam
```

#### :three: Chain of Thought
Guide the model through step-by-step reasoning:

```
We need to choose between holding our workshop in-person or online.

  Analyze this decision step by step:
  Step 1: List key factors to consider (costs, accessibility, engagement, logistics)
  Step 2: Evaluate each format against these factors
  Step 3: Identify the main trade-offs
  Step 4: Recommend the best option with justification
```

:bulb: math problems are poorly managed in general, and a good alternative is to ask to generate 
code to solve the problem instead.

#### :four: Output Formatting

Specify exactly how you want the response structured:

```
Analyze this meeting summary and structure your response as:

Key Decisions
  - [list decisions made]

Action Items
  - [person]: [task] - [deadline]

Open Questions
  - [questions requiring follow-up]

Use markdown formatting with these exact headings.
```

### More Techniques

#### Tree of Thoughts
Explore multiple reasoning paths:

```
"Consider three different approaches to solve this problem:
Approach 1: [method]
Approach 2: [method]
Approach 3: [method]

Evaluate each approach and recommend the best one."
```

#### Constitutional AI Prompting
Include principles and values:

```
"Provide advice on this ethical dilemma. Consider:
- Respect for individual autonomy
- Minimizing harm to all parties
- Fairness and justice
- Long-term consequences
..."
```

#### Negative Prompting
Explicitly state what to avoid:

```
"Write a product description that:
- Highlights key features
- Uses simple language
- Avoids technical jargon
- Does not make exaggerated claims
- Is under 100 words"
```

### Prompt Structure Templates

Example of structured prompt:

```
[ROLE] You are a [specific role]
[CONTEXT] Given this context: [background information]
[TASK] Your task is to: [specific instruction]
[FORMAT] Provide the output in this format: [format specification]
[CONSTRAINTS] Requirements: [limitations and guidelines]
```

A template for an analysis:

```
"Analyze the following [content type]:

[CONTENT]

Provide:
1. Summary (2-3 sentences)
2. Key insights (3-5 bullet points)
3. Recommendations (specific actions)
4. Potential concerns or limitations

Focus on [specific aspect] and consider [context]."
```

An example of **creative** writing:

```
"Write a [content type] that:
- Genre: [specify genre]
- Audience: [target audience]
- Tone: [desired tone]
- Length: [word count]
- Key elements to include: [list]
- Style: [writing style preference]"
```
 
### Domain-Specific Prompting

* Code Generation

```
"Write a Python function that:
- Function name: calculate_compound_interest
- Parameters: principal, rate, time, compound_frequency
- Returns: final amount
- Include: type hints, docstring, error handling
- Style: Follow PEP 8 conventions"
```

* Data Analysis

```
"Analyze this dataset:
[DATA]

1. Identify data types and structure
2. Find patterns and trends
3. Detect outliers or anomalies
4. Suggest visualization approaches
5. Recommend next analysis steps"
```

* Bioinformatics / Protein System Analysis

This is a real-world example of a **production-quality prompt** for analysing a protein system.
Notice how it combines several techniques from this page: explicit constraints ("Do not invent..."),
structured output format, a confidence assessment, and exhaustive protein classification — leaving
no room for the model to silently skip inputs or give a vague answer.

```
# Task

Analyse the biological functions of the provided protein system and identify its most
prominent coherent biological process.

Use established biological knowledge available in your training data. Do not invent
protein functions, interactions, annotations or experimental evidence.

# Instructions

1. Identify the known biological functions of the input proteins, accounting for the
   organism and biological context when provided.
2. Identify groups of proteins contributing to a common biological process, pathway
   or cellular machinery.
3. Select the most specific biological process that explains a substantial proportion
   of the protein system without relying on unsupported assumptions.
4. Describe how the proteins contribute to this process collectively, rather than
   providing isolated descriptions of individual proteins.
5. Distinguish established biological relationships from plausible but unverified
   functional associations. Do not infer direct physical interactions solely from
   membership in the same protein system.
6. Identify proteins that do not support the proposed process, have ambiguous
   identities or have insufficiently characterised functions.
7. If multiple distinct biological processes are represented, acknowledge this
   heterogeneity rather than artificially combining them into a single process.

# Functional coverage

Classify each input protein into one of the following mutually exclusive categories:

- **Direct:** Established participation in the proposed biological process.
- **Indirect:** Established functional relationship with the process without direct participation.
- **Other:** Known function that does not support the proposed process.
- **Unknown:** Insufficient information to assign a relationship.

Calculate direct functional coverage as the number of directly contributing proteins
divided by the total number of input proteins.

Account for every input protein. Do not silently omit proteins or count them more than once.

# Confidence assessment

Assign a qualitative confidence level to the proposed process name:

- **High:** The interpretation is strongly supported by established biological knowledge,
  with little ambiguity concerning the proposed process.
- **Medium:** The interpretation is biologically plausible but includes meaningful
  uncertainty, incomplete characterisation or competing explanations.
- **Low:** The interpretation relies substantially on indirect evidence, uncertain protein
  functions or speculative associations.
- **None:** No coherent biological process can be identified reliably.

Assess confidence separately from functional coverage. A confidently identified process
may explain only a subset of the protein system.

If no coherent biological process can be identified, use the name
"No coherent biological process identified" and assign a confidence of None.

# Output format

Name: [Specific biological process name]

LLM self-assessed confidence: [High / Medium / Low / None]

Functional coverage: [Direct proteins / Total proteins; percentage]

Analysis:
[Concise explanation of the biological process, functional protein groups, their
established relationships and relevant biological context.]

Protein classification:
- Direct: [Protein identifiers]
- Indirect: [Protein identifiers]
- Other: [Protein identifiers]
- Unknown: [Protein identifiers]

Limitations:
[Brief explanation of relevant uncertainties, unexplained proteins or alternative
interpretations.]

# Style

Be concise, factual and specific.
Avoid generic biological process names, unnecessary background information and
unsupported mechanistic claims.
Use standard biological terminology. Prefer names consistent with Gene Ontology
Biological Process terminology where appropriate, but do not invent ontology identifiers.

# Input

Organism: {organism}
Identifier type: {identifier_type}
Biological context: {context}
Network type: {network_type}
Proteins: {list}
```

:bulb: The `{placeholders}` at the bottom are **template variables** — replace them with
your actual organism, protein identifiers, and list before sending. This pattern (a fixed
instruction block + variable input block) is very robust for batch processing via the API.