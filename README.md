# AI Baker Agent 🍰🤖

An intelligent recipe conversion assistant built with Hugging Face's `smolagents` and OpenAI. This project explores the power of AI Agents by comparing two different execution strategies (`ToolCallingAgent` and `CodeAgent`) to solve practical baking math, such as converting volume to weight and scaling ingredients for different cake pan sizes.

## The Concept
In professional pastry making, precision is everything. This AI agent takes the guesswork out of recipe scaling. You can ask it complex questions in natural language (e.g., "I have a recipe with 2 cups of flour for a 20cm pan. How many grams do I need for a 26cm pan?"), and it will autonomously calculate the exact measurements.

## Features
* **Dual Agent Architecture:** * **Tool Calling Agent:** Uses custom Python tools to explicitly calculate ingredient weights and geometric pan ratios.
  * **Code Agent:** Autonomously writes and executes a Python script in a sandboxed environment to arrive at the final answer.
* **Ingredient Knowledge Base:** Built-in conversions for common baking ingredients (flour, sugar, butter, etc.).
* **Geometric Scaling:** Calculates the exact surface area ratio when switching between different round cake pans.

## Tech Stack
* Python
* `smolagents` (Hugging Face)
* OpenAI API (`gpt-4o-mini`)
* `python-dotenv`

## Setup & Installation

1. Clone the repository:
   ```bash
   git clone [https://github.com/ylzn567/your-repo-name.git](https://github.com/ylzn567/your-repo-name.git)
   cd your-repo-name
