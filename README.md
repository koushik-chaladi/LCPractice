"Hi" 

Task 1:
Q1.
A knowledge assistant orchestrates across a RAG system, answers analytic queries over an internal SQLite database, and remembers the user's latest N queries for follow-up.
 
Instructions:
 
• Prepare a small docs set for RAG ingestion.
• Implement a LangChain or Autogen agent for:  
o Handling document questions via RAG,
o Data analytics (NL → SQL → SQLite DB),
o Tracking recent user queries (use LangChain memory or similar).
• Design agent interactions so user can ask: "What was my last 2 queries?" or switch between doc/database/memory modes naturally.
• Provide a usage guide and transcript showing all modalities.
 
Marking (5):
 
• 1: RAG agent and database agent both functional
• 1: Memory/history tracking in place and usable
• 1: Correct agent switching/context handoff
• 1: OpenAI, LangChain used throughout
• 1: Cohesive demo transcript and code/comments



Task 2:
Q2.
A “smart assistant” that uses tool-calling for calculations, RAG for documentation retrieval, and code generation for developer queries — all orchestrated via OpenAI and LangChain, with a context-aware router using Autogen.
 
Instructions:
 
• Build three tool wrappers (calculator, doc RAG, code generator), each as a LangChain tool.
• Use an Autogen agent (router/controller) that, based on user’s intent (specified in the prompt), decides which underlying tool agent to invoke.
• All tools use OpenAI as their reasoning/generative backend.
• Test and document at least four user intents (e.g., “What’s the sum of…”, “Find doc…”, “Write a Python function…”, “What’s my task history?”).
• Document router logic and provide sample transcripts.
 
Marking (5):
 
• 1: Use of Autogen/LangChain router/pattern
• 1: At least three correctly wired tools with OpenAI
• 1: Intent-driven routing and response composition
• 1: Realistic user intent coverage demonstrated
• 1: Code clarity and sample run with multiple tasks




Task 3
Q3.
A personal learning assistant chains planning steps: gathers user profile, retrieves vector-based course/data info, plans sequence, then enables a follow-up chat, all with OpenAI, LangChain, and nested/chain workflow.
 
Instructions:
 
• Ingest a small dataset of courses into vector DB.
• Agent 1: Profile the learner via chat (OpenAI+LangChain).
• Agent 2: Retrieve courses/resources matching profile (RAG).
•     Agent 3: Plan custom path, answering “what’s next?” type follow-ups (OpenAI).
•     The flow uses sequential/nested pattern with explicit memory/context passing across all steps.
•     Must include sample user dialogue covering progression and follow-up/refinement questions.
 
Marking (5):
 
• 1: Each agent role/step executed and integrated
• 1: Nested/sequential workflow with clean context
• 1: RAG-powered course selection
• 1: Multi-turn dialogue w/ follow-up handled
• 1: README + transcript, code comments
