# CareerGraph

CareerGraph is a graph-based job recommendation application built using React, FastAPI, and CognoDB.

The application helps users discover suitable jobs based on their skills and identify the skills they need to learn for a selected job.

---

## Problem Statement

Finding suitable jobs based on a candidate's skills often requires comparing many relationships between users, skills, jobs, and companies.

CareerGraph models these relationships using a graph database.

A user can have multiple skills, a job can require multiple skills, and a company can offer multiple jobs.

This allows the application to find relevant jobs through graph traversal.

---

## Features

- Select current skills
- Get job recommendations
- Calculate job skill match percentage
- View job details
- View company information
- View required skills
- Identify missing skills
- Graph-based job recommendation
- REST APIs using FastAPI
- Parameterized Cypher queries
- Loading and error states

---

## Technology Stack

### Frontend

- React
- Vite
- JavaScript
- CSS

### Backend

- Python
- FastAPI
- Uvicorn
- Neo4j Python Driver
- Pydantic

### Database

- CognoDB
- openCypher
- Bolt protocol

---

## System Architecture

+----------------------+
|      React UI        |
|   localhost:5173     |
+----------+-----------+
           |
           | HTTP / JSON
           ↓
+----------------------+
|     FastAPI API      |
|   localhost:8000     |
+----------+-----------+
           |
           | Cypher
           ↓
+----------------------+
|       CognoDB        |
|     Graph Database   |
+----------------------+

---

## Graph Data Model

CareerGraph uses four main entities:

- User
- Skill
- Job
- Company

### Relationships

- `User -[:HAS_SKILL]-> Skill`
- `Job -[:REQUIRES]-> Skill`
- `Job -[:OFFERED_BY]-> Company`

### Graph Structure

                    +---------+
                    |  User   |
                    +---------+
                         |
                      HAS_SKILL
                         |
                         ↓
                    +---------+
                    |  Skill  |
                    +---------+
                         ↑
                      REQUIRES
                         |
                    +---------+
                    |   Job   |
                    +---------+
                         |
                      OFFERED_BY
                         |
                         ↓
                    +---------+
                    | Company |
                    +---------+
        

## Why a Graph Database?

CareerGraph is based on relationships between users, skills, jobs, and companies.

For example:

                        User
                        |
                        | HAS_SKILL
                        ↓
                        Skill
                        ↑
                        | REQUIRES
                        |
                        Job
                        |
                        | OFFERED_BY
                        ↓
                        Company

