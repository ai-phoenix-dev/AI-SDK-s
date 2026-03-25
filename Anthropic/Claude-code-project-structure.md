<img src="./logo.png" alt="Logo" width="200" />  

# Anthropic & Claude Code — Study Reference Template

> A personal reference guide covering Claude Code project structure, tooling, configuration, and key concepts for AI-assisted development.

---

## Table of Contents

- [Project Structure](#project-structure)
- [CLAUDE.md Files](#claudemd-files)
- [Hooks Configuration](#hooks-configuration)
- [Package Installs](#package-installs)
- [TypeScript Setup](#typescript-setup)
- [Python Type Checking](#python-type-checking)
- [Zod Schema Validation](#zod-schema-validation)
- [MCP Servers](#mcp-servers)
- [Claude Code Tool Names](#claude-code-tool-names)
- [Thinking Modes](#thinking-modes)
- [Key Commands](#key-commands)
- [Notes](#notes)

---

## Project Structure

A full-stack application structured for Claude Code compatibility. CLAUDE.md files sit at the root and in each major subfolder so Claude loads only the relevant context for the area it is working in.

```
my-app/
│
├── .claude/                          # All Claude Code config lives here
│   ├── settings.json                 # Hooks configuration (shared with team)
│   ├── settings.local.json           # Personal hooks (gitignored)
│   ├── hooks/                        # Hook shell scripts
│   │   ├── auto-format.sh            # Runs prettier/black after edits
│   │   ├── security-check.sh         # Blocks dangerous bash commands
│   │   ├── run-tests.sh              # Runs tests after file changes
│   │   └── notify.sh                 # Desktop notification on idle
│   ├── commands/                     # Custom slash commands
│   │   ├── review.md
│   │   └── deploy.md
│   └── skills/                       # Claude Code skills
│
├── CLAUDE.md                         # Root — global project rules
│
├── frontend/
│   ├── CLAUDE.md                     # Frontend specific rules
│   ├── src/
│   │   ├── components/
│   │   ├── pages/
│   │   ├── schemas/                  # Zod validation schemas
│   │   │   ├── user.schema.ts
│   │   │   └── api.schema.ts
│   │   └── types/                    # TypeScript type definitions
│   │       ├── api.types.ts
│   │       ├── user.types.ts
│   │       └── index.ts
│   ├── tsconfig.json                 # TypeScript compiler config
│   ├── tsconfig.build.json           # Production build config
│   └── package.json
│
├── backend/
│   ├── CLAUDE.md                     # Backend specific rules
│   ├── app.py                        # Entry point (Flask / FastAPI)
│   ├── src/
│   │   ├── routes/
│   │   ├── models/
│   │   └── schemas/                  # Pydantic schemas
│   │       ├── user.schema.py
│   │       └── api.schema.py
│   ├── tests/
│   ├── mypy.ini                      # Python type checker config
│   └── requirements.txt
│
├── .gitignore                        # Must include settings.local.json
└── README.md
```

> **Rule:** Config that affects the whole team goes in version control. Personal config stays in `settings.local.json` which is gitignored.

---

## CLAUDE.md Files

CLAUDE.md files are instruction files Claude Code reads automatically. They are **not guaranteed rules** — they are advisory. Use hooks for rules that must always be enforced.

### Root CLAUDE.md (Global Rules)

```markdown
# Project Overview
Full-stack app: FastAPI backend + React/TypeScript frontend.

## Tech Stack
- Backend: Python 3.12, FastAPI, PostgreSQL, Pydantic
- Frontend: TypeScript, React, Tailwind CSS, Zod

## General Rules
- Always run tests before committing
- Never modify .env files directly
- Use Pydantic for all data validation on backend
- Use Zod for all API response validation on frontend

## File Structure
- Backend code lives in /backend/src
- Frontend code lives in /frontend/src
- Shared types live in /frontend/src/types
```

### Frontend CLAUDE.md

```markdown
# Frontend Rules
- Always use TypeScript strict mode
- Run `npm run type-check` after every component change
- Never use the `any` type
- Components go in /src/components
- Pages go in /src/pages
- Validate all API responses with Zod before using the data
```

### Backend CLAUDE.md

```markdown
# Backend Rules
- Use Pydantic models for all request/response schemas
- Run mypy after every Python file change
- All route functions must have full type annotations
- Never use raw SQL — use SQLAlchemy ORM only
```

---

## Hooks Configuration

Hooks are **deterministic rules** — unlike CLAUDE.md they are guaranteed to execute every time regardless of what the model decides.

### Hook Event Types

| Event | When It Fires | Can Block? |
|---|---|---|
| `SessionStart` | When a session begins | No |
| `SessionEnd` | When a session ends | No |
| `PreToolUse` | Before Claude uses any tool | **Yes** |
| `PostToolUse` | After Claude uses a tool | No |
| `PostToolUseFailure` | After a tool fails | No |
| `PermissionRequest` | When Claude asks permission | Yes |
| `Notification` | When Claude needs your attention | No |
| `Stop` | When Claude finishes responding | Can delay |
| `UserPromptSubmit` | Before your prompt is processed | Yes |

### Exit Code Semantics

| Exit Code | Meaning |
|---|---|
| `0` | Success — proceed |
| `1` | Non-blocking error — action still proceeds |
| `2` | **Block the action** — use this for security gates |

### settings.json Example

```json
{
  "hooks": {
    "PostToolUse": [
      {
        "matcher": "Write|Edit|MultiEdit",
        "hooks": [
          {
            "type": "command",
            "command": ".claude/hooks/auto-format.sh",
            "statusMessage": "Formatting..."
          }
        ]
      }
    ],
    "PreToolUse": [
      {
        "matcher": "Bash",
        "hooks": [
          {
            "type": "command",
            "command": ".claude/hooks/security-check.sh"
          }
        ]
      }
    ],
    "Stop": [
      {
        "hooks": [
          {
            "type": "command",
            "command": ".claude/hooks/run-tests.sh"
          }
        ]
      }
    ],
    "Notification": [
      {
        "matcher": "",
        "hooks": [
          {
            "type": "command",
            "command": ".claude/hooks/notify.sh"
          }
        ]
      }
    ]
  }
}
```

### Auto-Format Hook Example

```bash
#!/bin/bash
# .claude/hooks/auto-format.sh

INPUT=$(cat)
FILE=$(echo "$INPUT" | jq -r '.tool_input.file_path // .tool_input.path // empty')

if [ -z "$FILE" ] || [ ! -f "$FILE" ]; then
  exit 0
fi

EXT="${FILE##*.}"
case "$EXT" in
  js|jsx|ts|tsx|json|css|md) npx prettier --write "$FILE" 2>/dev/null ;;
  py) black --quiet "$FILE" 2>/dev/null ;;
  go) gofmt -w "$FILE" 2>/dev/null ;;
esac

exit 0
```

### Security Gate Hook Example

```bash
#!/bin/bash
# .claude/hooks/security-check.sh
# Blocks dangerous bash commands before they execute

COMMAND=$(cat | jq -r '.tool_input.command // empty')

PATTERNS=('rm\s+-rf\s+/' 'mkfs\.' 'dd\s+if=' 'chmod\s+-R\s+777\s+/')

for p in "${PATTERNS[@]}"; do
  if echo "$COMMAND" | grep -qE "$p"; then
    jq -n --arg r "Blocked: $p detected" \
      '{hookSpecificOutput:{hookEventName:"PreToolUse",permissionDecision:"deny",permissionDecisionReason:$r}}'
    exit 2
  fi
done

exit 0
```

---

## Package Installs

### Claude Code CLI

```bash
# Install Claude Code globally
npm install -g @anthropic-ai/claude-code

# Verify installation
claude --version

# Start a session
claude
```

### Frontend — TypeScript & Validation

```bash
# Initialise project
npm init -y

# TypeScript
npm install -D typescript
npm install -D ts-node
npx tsc --init

# Zod — runtime type validation
npm install zod

# Prettier — code formatter
npm install -D prettier

# ESLint — linter
npm install -D eslint @typescript-eslint/parser @typescript-eslint/eslint-plugin

# React (if applicable)
npm install react react-dom
npm install -D @types/react @types/react-dom
```

### Frontend — Playwright for Browser Testing

```bash
# Playwright MCP server — browser control via Claude Code
npm install -g @modelcontextprotocol/server-playwright

# Or add via Claude Code directly
claude mcp add playwright npx @playwright/mcp@latest

# Install browsers
npx playwright install chromium
npx playwright install firefox     # Only if cross-browser testing needed

# Playwright test runner
npm install -D @playwright/test
```

### Frontend — Additional MCP Servers

```bash
# Chrome DevTools MCP — debugging, network, DOM inspection
claude mcp add chrome-devtools --scope user npx chrome-devtools-mcp@latest

# GitHub MCP
claude mcp add github npx @modelcontextprotocol/server-github

# Verify MCP servers are loaded
/mcp
```

### Backend — Python

```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate          # Mac/Linux
venv\Scripts\activate             # Windows

# FastAPI + server
pip install fastapi uvicorn

# Pydantic — data validation (included with FastAPI)
pip install pydantic

# Type checker
pip install mypy

# Code formatter
pip install black

# Linter
pip install ruff

# Testing
pip install pytest pytest-asyncio
```

### Generate Project Tree

```bash
# Mac/Linux
tree -a -I 'node_modules|.git|__pycache__|.venv' --dirsfirst

# Install tree if not available (Mac)
brew install tree

# Via npm (cross platform)
npx tree-node-cli --ignore "node_modules,.git,__pycache__" -a
```

---

## TypeScript Setup

### tsconfig.json (Strict Mode)

```json
{
  "compilerOptions": {
    "target": "ES2022",
    "module": "ESNext",
    "moduleResolution": "bundler",
    "strict": true,
    "noImplicitAny": true,
    "strictNullChecks": true,
    "noUnusedLocals": true,
    "noUnusedParameters": true,
    "noImplicitReturns": true,
    "esModuleInterop": true,
    "skipLibCheck": true,
    "outDir": "./dist",
    "rootDir": "./src"
  },
  "include": ["src/**/*"],
  "exclude": ["node_modules", "dist"]
}
```

### package.json Scripts

```json
{
  "scripts": {
    "type-check": "tsc --noEmit",
    "build": "tsc",
    "lint": "eslint src --ext .ts,.tsx",
    "format": "prettier --write src/**/*.{ts,tsx}",
    "test": "jest"
  }
}
```

### Type Definition Pattern

```typescript
// src/types/user.types.ts
export interface User {
  id: string
  name: string
  email: string
  age: number
  createdAt: Date
}

export interface ApiResponse<T> {
  data: T
  total: number
  status: "success" | "error"
}
```

---

## Python Type Checking

### mypy.ini

```ini
[mypy]
strict = true
ignore_missing_imports = false
disallow_untyped_defs = true
disallow_any_explicit = true
warn_return_any = true
warn_unused_ignores = true
```

### Pydantic Schema Example

```python
# backend/src/schemas/user.schema.py
from pydantic import BaseModel, EmailStr
from datetime import datetime

class UserBase(BaseModel):
    name: str
    email: EmailStr
    age: int

class UserCreate(UserBase):
    password: str

class UserResponse(UserBase):
    id: str
    created_at: datetime

    class Config:
        from_attributes = True
```

### FastAPI Route With Full Type Annotations

```python
# backend/src/routes/users.py
from fastapi import APIRouter, HTTPException
from src.schemas.user import UserCreate, UserResponse

router = APIRouter()

@router.post("/users", response_model=UserResponse)
async def create_user(user: UserCreate) -> UserResponse:
    # FastAPI + Pydantic validates the request body automatically
    return UserResponse(id="123", **user.dict())
```

### Run Type Checker

```bash
# Run mypy across entire backend
mypy backend/src

# Run on a single file
mypy backend/src/routes/users.py
```

---

## Zod Schema Validation

The standard pattern — define the schema once, infer the TypeScript type from it. No duplication.

### Schema Definition

```typescript
// src/schemas/user.schema.ts
import { z } from "zod"

export const UserSchema = z.object({
  id: z.string().uuid(),
  name: z.string().min(1).max(100),
  email: z.string().email(),
  age: z.number().int().min(0).max(150),
  createdAt: z.string().datetime()
})

export const ApiResponseSchema = <T extends z.ZodTypeAny>(dataSchema: T) =>
  z.object({
    data: dataSchema,
    total: z.number(),
    status: z.enum(["success", "error"])
  })

// TypeScript types inferred automatically — no duplication
export type User = z.infer<typeof UserSchema>
export type ApiResponse<T> = {
  data: T
  total: number
  status: "success" | "error"
}
```

### Validating API Responses

```typescript
// src/api/users.ts
import { UserSchema } from "../schemas/user.schema"

async function fetchUser(id: string) {
  const response = await fetch(`/api/users/${id}`)
  const raw = await response.json()

  // Validates at runtime — throws if API returns unexpected shape
  const user = UserSchema.parse(raw)

  return user  // Fully typed, guaranteed correct shape
}
```

---

## MCP Servers

MCP (Model Context Protocol) servers extend Claude Code with external tool access. Tools appear in Claude Code with the naming pattern: `mcp__servername__toolname`.

### Common MCP Servers

| Server | Install Command | Use Case |
|---|---|---|
| Playwright | `claude mcp add playwright npx @playwright/mcp@latest` | Browser testing |
| Chrome DevTools | `claude mcp add chrome-devtools npx chrome-devtools-mcp@latest` | Debugging |
| GitHub | `claude mcp add github npx @modelcontextprotocol/server-github` | PRs, issues |
| Filesystem | `claude mcp add filesystem npx @modelcontextprotocol/server-filesystem` | File access |

### MCP Hook Matchers

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "mcp__playwright__.*",
        "hooks": [{ "type": "command", "command": "echo Playwright tool used" }]
      },
      {
        "matcher": "mcp__github__.*",
        "hooks": [{ "type": "command", "command": "echo GitHub tool used" }]
      }
    ]
  }
}
```

---

## Claude Code Tool Names

| Tool Name | Purpose |
|---|---|
| `Read` | Read a file |
| `Edit`, `MultiEdit` | Edit an existing file |
| `Write` | Create a file and write to it |
| `Bash` | Execute a shell command |
| `Glob` | Find files/folders based on a pattern |
| `Grep` | Search for content within files |
| `LS` | List files and directories |
| `Task` | Create a sub-agent to complete a task |
| `WebFetch` | Fetch a specific URL |
| `WebSearch` | Search the web |
| `TodoRead`, `TodoWrite` | Read/write the session task list |
| `NotebookRead`, `NotebookEdit` | Read/edit Jupyter notebooks |
| `AskFollowUpQuestion` | Ask the user a clarifying question |
| `ExitPlanMode` | Signal planning is done, await approval |
| `mcp__playwright__browser_navigate` | Navigate browser via Playwright MCP |
| `mcp__playwright__browser_click` | Click an element via Playwright MCP |
| `mcp__playwright__browser_snapshot` | Capture accessibility tree snapshot |
| `mcp__github__create_pull_request` | Create a GitHub PR |
| `mcp__github__search_repositories` | Search GitHub repositories |

---

## Thinking Modes

Thinking modes only work in Claude Code CLI — not in Claude.ai web or the API unless explicitly configured.

| Keyword | Token Budget | Use For |
|---|---|---|
| *(none)* | Default | Simple tasks, quick edits |
| `think` | ~4,000 tokens | Routine refactoring |
| `think hard` / `megathink` | ~10,000 tokens | New features, debugging |
| `ultrathink` | ~31,999 tokens | Architecture, complex migrations |
| `/effort low` | Minimal | Quick lookups, simple tasks |
| `/effort medium` | Moderate | Standard development work |
| `/effort high` | Maximum | Persistent across session |

### Usage

```bash
# Keyword prepended to prompt — applies to next turn only
ultrathink Redesign the authentication system to use OAuth2

# Slash command — persists until changed
/effort high
> Refactor the database layer to add connection pooling
```

> **Note:** `ultrathink` was removed in January 2026 then restored in v2.1.68 (March 2026) following community feedback on GitHub issue #19098.

---

## Key Commands

### Starting Claude Code

```bash
# Start a new session in current directory
claude

# Start with a specific prompt
claude "Explain the project structure"

# Continue most recent session
claude --continue

# Resume a specific session
claude --resume

# Plan mode (headless)
claude -p "Refactor auth system" --plan
```

### During a Session

| Command | Purpose |
|---|---|
| `Shift + Tab` (twice) | Enter / exit plan mode |
| `/plan` | Enter plan mode |
| `/effort low\|medium\|high` | Set thinking effort level |
| `Ctrl + G` | Open plan in text editor |
| `Ctrl + O` | Toggle verbose mode |
| `/mcp` | View connected MCP servers |
| `/hooks` | View configured hooks |
| `/rename` | Name the current session |
| `/init` | Generate CLAUDE.md from codebase scan |
| `terraform init` | Initialise Terraform (outside Claude) |
| `terraform plan` | Preview infrastructure changes |
| `terraform apply` | Apply infrastructure changes |
| `terraform destroy` | Tear down all resources |

---

## Notes

> Use this section to add personal notes, observations, and things to revisit.

- [ ] Set up Playwright MCP for local browser testing
- [ ] Configure auto-format hook for Python and TypeScript
- [ ] Add security gate hook before going into autonomous mode
- [ ] Explore Agent Teams for parallel workloads
- [ ] Read Anthropic's official best practices guide at docs.anthropic.com

---

*Last updated: March 2026*
*Reference: https://docs.anthropic.com/en/docs/claude-code/overview*
