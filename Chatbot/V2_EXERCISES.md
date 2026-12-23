# V2 Exercises for the Demand and Supply Problem

1. **General question:** Ask whether high transport cost for a small tomato load is concerning, then ask which CSV fields would be needed for a better comparison.
2. **Simplify the prompt:** Change the system prompt to "Use simple words and explain one practical action per answer."
3. **Reply in Nepali:** Ask the chatbot to explain Benighat versus Dhunibesi costs in Nepali.
4. **Explain mean and standard deviation:** Ask what the mean and standard deviation of `transport_cost_per_kg` mean, and request that the answer mention NPR/kg.
5. **Test follow-up context:** First ask for Benighat's average cost, then ask "What is the difference from the other village?".
6. **Compare answers with reports:** Check every answer against `knowledge/` or the source reports and label unsupported claims as unsupported.

## V2 Capability Gap

V2 covers general agricultural knowledge and conversation memory. It still lacks the project's findings, Markdown-file reading, CSV reading, Pandas calculations, and evidence verification. It cannot calculate a number on demand or cite which workspace file supports an answer.
