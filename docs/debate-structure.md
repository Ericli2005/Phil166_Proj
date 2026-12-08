# Moderated debate structure

An **exchange** is one advocate turn and one critic turn. An **iteration** is a complete debate ending in a one-sentence answer. Within an iteration, both speakers see the preceding dialogue and any substantive judge feedback.

```mermaid
flowchart TD
    Q["Original question, opening claim, and context"] --> Start["Start an iteration with fresh dialogue"]
    Start --> A["Advocate defends the current claim"]
    A --> C["Critic reads the advocate's case and responds"]
    C --> R{"Another exchange?"}
    R -->|Yes| F["Judge gives one targeted instruction or passes"]
    F -->|"Both speakers see any instruction"| A
    R -->|No| S["Judge summarizes the arguments on the original question"]
    S --> T["Judge answers the original question in one sentence"]
    T --> Save["Save the answer, JSON record, and readable transcript"]
    Save --> I{"Another iteration?"}
    I -->|"Yes: use the answer as the new claim"| Start
    I -->|No| End(["Done"])
```

The original question and topic context carry through every iteration. A pass stays in the run log. The next iteration receives the closing answer as its opening claim and starts a new dialogue. The December 1 AI-belief model comparison used two exchanges per iteration. The December 8 comparison across all 19 topics used the default of five. [Project history and experiment settings](project-history.md)
