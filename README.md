# Smart Task Assistant

## Overview

Smart Task Assistant is an AI-powered workflow application built using LangGraph, LangChain, ChatGroq, FastAPI, and Pydantic. The project demonstrates how Large Language Models can be integrated into structured workflows instead of relying on a single prompt-response interaction.

The application analyzes a user's request, classifies it into a predefined category, generates a personalized plan, reviews the generated output, and returns the final response. If the generated plan does not satisfy the review criteria, the workflow automatically retries until either an acceptable result is produced or the maximum retry limit is reached.

The project follows a modular architecture where each component has a single responsibility, making it maintainable, scalable, and easy to extend.

---

# Objectives

The primary objectives of this project are:

- Learn workflow orchestration using LangGraph.
- Understand state management across multiple nodes.
- Implement conditional routing within an AI workflow.
- Integrate ChatGroq as the language model.
- Use Pydantic Structured Outputs for reliable LLM responses.
- Build reusable prompt templates using LangChain.
- Expose the workflow through FastAPI REST APIs.
- Design a clean and maintainable project architecture following industry practices.

---

# Technologies Used

- Python
- LangGraph
- LangChain
- ChatGroq
- FastAPI
- Pydantic
- python-dotenv
- Uvicorn

---

# Project Architecture

```
                   User
                     │
                     ▼
              FastAPI Endpoint
                     │
                     ▼
             LangGraph Workflow
                     │
                     ▼
              Greeting Node
                     │
                     ▼
              Analyzer Node
                     │
        ┌────────────┼────────────┐
        │            │            │
        ▼            ▼            ▼
     Study       Fitness      General
        │            │            │
        └────────────┼────────────┘
                     ▼
              Reviewer Node
                     │
        ┌────────────┴────────────┐
        │                         │
    Approved                 Needs Revision
        │                         │
        ▼                         │
       END ◄──────────────────────┘
              Retry Planner
```

The workflow is managed using LangGraph's StateGraph, where each node performs a specific task and updates the shared application state.

---

# Folder Structure

```
smart-task-assistant/

│
├── api/
│   └── routes.py
│
├── graph/
│   ├── builder.py
│   ├── router.py
│   ├── review_router.py
│   └── state.py
│
├── nodes/
│   ├── greeting.py
│   ├── analyzer.py
│   ├── study.py
│   ├── fitness.py
│   ├── general.py
│   └── reviewer.py
│
├── prompts/
│   ├── analyzer.py
│   ├── planner.py
│   └── reviewer.py
│
├── schemas/
│   ├── request.py
│   └── output.py
│
├── services/
│   ├── llm.py
│   └── planner_service.py
│
├── app.py
├── config.py
├── requirements.txt
├── .env.example
└── README.md
```

---

# Working of the Project

The project follows a workflow-based execution model instead of a traditional chatbot architecture.

## Step 1: User Request

The user submits a request through the FastAPI endpoint.

Example:

```
Help me prepare for my Java interview.
```

---

## Step 2: Greeting Node

The workflow begins with the greeting node, which initializes the interaction and prepares the workflow state.

---

## Step 3: Analyzer Node

The analyzer examines the user's request and classifies it into one of the supported categories.

Current supported categories:

- Study
- Fitness
- General

The classification result is stored inside the shared graph state.

---

## Step 4: Planner Node

Depending on the detected category, LangGraph routes the workflow to the corresponding planner node.

Study Node

Generates study schedules and learning plans.

Fitness Node

Generates workout routines and health plans.

General Node

Generates plans for general productivity and miscellaneous tasks.

Each planner uses ChatGroq along with LangChain Prompt Templates to generate structured responses.

---

## Step 5: Reviewer Node

The generated plan is evaluated by the reviewer node.

The reviewer determines whether:

- The generated response is acceptable.
- Additional improvements are required.

The review result is also stored in the graph state.

---

## Step 6: Retry Logic

If the review is not approved, the workflow automatically routes back to the planner node.

This retry loop continues until:

- The plan is approved, or
- The maximum retry count is reached.

---

## Step 7: Final Response

The final reviewed plan is returned through the FastAPI endpoint.

---

# LangGraph Concepts Implemented

This project demonstrates the following LangGraph concepts:

- StateGraph
- Shared State
- Nodes
- Directed Edges
- Conditional Edges
- Graph Compilation
- Graph Invocation
- State Updates
- Workflow Routing
- Retry Loop
- Modular Workflow Design

---

# LangChain Concepts Implemented

The project also demonstrates several LangChain concepts:

- Chat Models
- ChatPromptTemplate
- Prompt Variables
- LCEL Chains
- Structured Outputs
- Pydantic Integration
- Service Layer Design

---

# API Endpoints

## Health Check

```
GET /health
```

Returns the application status.

---

## Task Classification

```
POST /classify
```

Request

```json
{
    "query":"Help me prepare for Java."
}
```

Response

```json
{
    "category":"study"
}
```

---

## Generate Plan

```
POST /plan
```

Request

```json
{
    "query":"Create a Java study plan."
}
```

Response

```json
{
    "title":"Java Study Plan",
    "steps":[
        "...",
        "...",
        "..."
    ],
    "tips":[
        "...",
        "..."
    ],
    "approved":true,
    "feedback":"Looks good."
}
```

---

# Design Principles

The project follows several software engineering principles.

Single Responsibility Principle

Each module performs only one specific task.

Examples:

- Nodes contain workflow logic.
- Services contain LLM interactions.
- Prompts contain prompt templates.
- Schemas define structured outputs.

Separation of Concerns

Business logic, prompts, graph orchestration, API routing, and configuration are maintained independently.

Reusable Components

Prompt templates and LLM services are reused across multiple nodes.

Structured Data

Pydantic models ensure consistent communication between the LLM and application.

Configuration Management

Sensitive values such as API keys are managed through environment variables.

---

# Features

- Workflow-based AI application
- Modular architecture
- FastAPI REST APIs
- LangGraph orchestration
- Conditional routing
- Retry mechanism
- Prompt abstraction
- Shared workflow state
- Structured LLM outputs
- Pydantic validation
- ChatGroq integration
- Configurable environment variables

---

# Learning Outcomes

This project helped in understanding the practical implementation of workflow-driven AI systems.

The following concepts were explored:

- Designing modular AI applications.
- Building workflows using LangGraph.
- Managing application state across multiple nodes.
- Creating reusable prompt templates.
- Using structured outputs with Pydantic.
- Integrating ChatGroq with LangChain.
- Implementing conditional routing.
- Designing retry-based AI workflows.
- Exposing AI workflows through FastAPI.
- Organizing production-style Python projects.

---

# Future Enhancements

Possible improvements include:

- Persistent memory across conversations.
- Human-in-the-loop workflows.
- Multi-agent collaboration.
- Database integration.
- Authentication and user management.
- Conversation history.
- Streaming responses.
- Deployment using Docker and cloud platforms.
- Support for additional planning categories.

---

# Conclusion

Smart Task Assistant demonstrates how modern AI applications can be built using workflow orchestration instead of simple prompt-response interactions.

The project combines LangGraph for workflow management, LangChain for prompt engineering, ChatGroq for language model inference, Pydantic for structured outputs, and FastAPI for API development.

The modular architecture allows the application to be easily extended while maintaining clean separation between workflow orchestration, business logic, prompt engineering, and API communication.