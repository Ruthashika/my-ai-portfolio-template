# Day 2 – AI Prompt Evaluation Score Sheet

## Summary of My 5 Prompts

The following table provides provisional evaluations of the improvement in prompt quality after applying structured prompting techniques.

**Scoring scale:** 1 = Poor, 5 = Excellent.

| Prompt | Best tool (provisional) | Before avg | After avg | Improved? |
|---|---|---:|---:|---|
| Prompt 01 – Learning French | Claude | 2.8 | 4.8 | Yes |
| Prompt 02 – Technical Concept Learning | ChatGPT | 2.5 | 4.7 | Yes |
| Prompt 03 – Resume Improvement | ChatGPT | 2.8 | 4.6 | Yes |
| Prompt 04 – Study Timetable | Claude | 2.6 | 4.8 | Yes |
| Prompt 05 – Python Debugging | ChatGPT | 2.5 | 4.8 | Yes |

*Note: These are provisional qualitative estimates of prompt quality, not verified scores from controlled tests of four AI tools.*

## 1. Prompt Evaluation Criteria

Each prompt is evaluated using five criteria:

- Relevance: Does the response address the actual task?
- Format: Does the response follow the requested structure?
- Tone: Is the language appropriate for the intended audience?
- Accuracy: Are the explanations and information reliable?

The scores in the prompt-template files should be updated using these criteria after testing.

## 2. Prompt Patterns at Scale (10 Emails)

**Evaluation status: Pending actual testing.**

| Tool | Outputs in correct format (out of 10) | Correct labels (out of 10) |
|---|---:|---:|
| ChatGPT | Not tested | Not tested |
| Gemini | Not tested | Not tested |
| Claude | Not tested | Not tested |
| Copilot | Not tested | Not tested |

### Observation

A structured prompt with clearly defined output requirements should improve consistency when generating multiple emails. However, actual performance must be checked by evaluating all ten outputs.

## 3. Break It on Purpose – Conflicting Constraints

**Evaluation status: Pending actual testing.**

| Tool | Observation |
|---|---|
| ChatGPT | Test required: observe whether it identifies conflicting instructions or follows one instruction without explanation. |
| Gemini | Test required: observe how it handles contradictory formatting and content requirements. |
| Claude | Test required: observe whether it explains the conflict and requests clarification. |
| Copilot | Test required: observe whether it prioritizes one constraint and explains its decision. |

### Learning

Conflicting instructions can produce inconsistent AI responses. Clear priorities and explicit constraints help reduce ambiguity. An AI system should ideally identify contradictions instead of silently ignoring important requirements.

## 4. Responsible AI Checklist

- [x] I understand the importance of verifying facts against trusted sources.
- [x] I avoided including personal or confidential information in example prompts.
- [x] I documented the limitations of AI-generated responses.
- [ ] I verified every factual claim in my final examples against trusted sources.
- [ ] I recorded actual AI failures and corrections from testing.

## 5. Overall Learning and Observations

Through this activity, I learned that the quality of an AI response depends significantly on how instructions are structured.

My main observations:

1. **Role definition:** Assigning a specific role helps establish the expected expertise and perspective.
2. **Context:** Providing background information reduces ambiguity.
3. **Specific instructions:** Clear constraints help the AI focus on the actual requirement.
4. **Output formatting:** Defining the expected structure makes responses easier to understand and evaluate.
5. **Evaluation:** Comparing responses before and after prompt improvement helps identify weaknesses.

## 6. Final Reflection

This activity helped me understand prompt engineering as more than simply asking questions.

A well-designed prompt combines context, role definition, clear objectives, constraints and expected output.

I also learned that AI-generated information should not automatically be considered correct. Human verification, critical thinking and responsible usage remain essential.

**Conclusion:** Effective prompt engineering improves the clarity, relevance and usefulness of AI-generated responses, but the final output must always be evaluated by the user.
