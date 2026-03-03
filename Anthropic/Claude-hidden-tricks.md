# The Ultimate Claude Code Guide: Every Hidden Trick, Hack, and Power Feature You Need to Know

> **Source:** [dev.to/holasoymalva](https://dev.to/holasoymalva/the-ultimate-claude-code-guide-every-hidden-trick-hack-and-power-feature-you-need-to-know-2l45) — by Leon Martin
> **Tags:** #programming #ai #productivity #python

---

Most devs use Claude Code like a fancy autocomplete tool. But under the hood it's a full AI dev platform disguised as a terminal. This guide covers hooks, custom agents, slash command automations, MCP integration hacks, context sorcery with CLAUDE.md, and CLI flags for developer god mode.

---

## Part 1: Hooks — The Ultimate Automation Framework

Claude Code hooks are shell commands that execute automatically at specific points in the development lifecycle. They give you deterministic control over Claude's behaviour.

### The 8 Hook Types

**1. UserPromptSubmit** — Fires immediately when you submit a prompt, before Claude processes it.

```json
{
  "hooks": {
    "UserPromptSubmit": [{
      "hooks": [{
        "type": "command",
        "command": "echo 'Prompt submitted at $(date)' >> ~/.claude/prompt-log.txt"
      }]
    }]
  }
}
```

**2. PreToolUse** — Runs before Claude executes any tool. Great for validation and security.

```json
{
  "hooks": {
    "PreToolUse": [{
      "matcher": "Bash",
      "hooks": [{
        "type": "command",
        "command": "if [[ \"$CLAUDE_TOOL_INPUT\" == *\"rm -rf\"* ]]; then echo 'Dangerous command blocked!' && exit 2; fi"
      }]
    }]
  }
}
```

**3. PostToolUse** — Executes after successful tool completion.

```json
{
  "hooks": {
    "PostToolUse": [{
      "matcher": "Edit|Write",
      "hooks": [{
        "type": "command",
        "command": "if [[ \"$CLAUDE_FILE_PATHS\" =~ \\.(ts|tsx)$ ]]; then prettier --write \"$CLAUDE_FILE_PATHS\"; fi"
      }]
    }]
  }
}
```

**4. Notification** — Fires when Claude sends notifications (permission requests, waiting for input).

```json
{
  "hooks": {
    "Notification": [{
      "hooks": [{
        "type": "command",
        "command": "osascript -e 'display notification \"Claude needs attention\" with title \"Claude Code\"'"
      }]
    }]
  }
}
```

**5. Stop** — Runs when Claude finishes responding.

```json
{
  "hooks": {
    "Stop": [{
      "hooks": [{
        "type": "command",
        "command": "python ~/.claude/hooks/generate_completion.py"
      }]
    }]
  }
}
```

**6. SubagentStop** — Fires when Claude Code sub-agents finish.

```json
{
  "hooks": {
    "SubagentStop": [{
      "hooks": [{
        "type": "command",
        "command": "echo 'Subagent task completed at $(date)' >> ~/.claude/subagent-log.txt"
      }]
    }]
  }
}
```

**7. PreCompact** — Runs before context compaction (when Claude's memory gets too full).

```json
{
  "hooks": {
    "PreCompact": [{
      "hooks": [{
        "type": "command",
        "command": "cp ~/.claude/current-session.jsonl ~/.claude/backups/session-$(date +%s).jsonl"
      }]
    }]
  }
}
```

**8. SessionStart** — Executes when starting new sessions.

```json
{
  "hooks": {
    "SessionStart": [{
      "hooks": [{
        "type": "command",
        "command": "git status > /tmp/claude-git-context.txt && echo 'Development context loaded'"
      }]
    }]
  }
}
```

### Advanced Hook Patterns

**Environment Variables available to hooks:**

- `CLAUDE_PROJECT_DIR` — Current project directory
- `CLAUDE_FILE_PATHS` — Files being modified
- `CLAUDE_TOOL_INPUT` — Tool parameters (JSON format)

**Conditional Execution:**

```json
{
  "hooks": {
    "PreToolUse": [{
      "matcher": "Edit",
      "hooks": [{
        "type": "command",
        "command": "if [[ -f package.json ]] && grep -q '\"production\"' package.json; then npm run lint; fi"
      }]
    }]
  }
}
```

**JSON Response Control** — Hooks can return structured JSON:

```python
import json
import sys

response = {
    "continue": True,
    "feedback": "Code quality check passed",
    "modify_prompt": False
}

print(json.dumps(response))
```

---

## Part 2: MCP — The Universal Connector

Model Context Protocol (MCP) connects Claude Code to external tools and data sources.

### Essential MCP Servers

```bash
# GitHub Integration
claude mcp add github -- npx @modelcontextprotocol/server-github

# Database Access
claude mcp add postgres -- npx @modelcontextprotocol/server-postgres

# File System Operations
claude mcp add filesystem -- npx @modelcontextprotocol/server-filesystem

# Web Browsing with Puppeteer
claude mcp add puppeteer -- npx @modelcontextprotocol/server-puppeteer

# Figma Design Integration
claude mcp add figma -- npx @modelcontextprotocol/server-figma

# Slack Integration
claude mcp add slack -- npx @modelcontextprotocol/server-slack
```

### MCP Configuration Scopes

MCP servers can be configured at three levels:

```bash
# User Scope (Global) — available across all projects
claude mcp add github -s user -- npx @modelcontextprotocol/server-github

# Local Scope (Project-specific) — only for current project
claude mcp add postgres -s local -- npx @modelcontextprotocol/server-postgres

# Project Scope (Team-shared) — committed to repository
claude mcp add figma -s project -- npx @modelcontextprotocol/server-figma
```

### Advanced MCP Techniques

```bash
# Custom MCP server configuration
claude mcp add-json custom-server '{
  "command": "node",
  "args": ["./custom-mcp-server.js"],
  "env": { "API_KEY": "your-api-key" }
}'

# Debug MCP connection issues
claude --mcp-debug

# Increase MCP output token limit
export MAX_MCP_OUTPUT_TOKENS=50000

# Import from Claude Desktop
claude mcp add-from-claude-desktop
```

---

## Part 3: Custom Slash Commands — Your Personal Automation Arsenal

Create `.claude/commands/` directory and add markdown files.

### Example Commands

**Project Setup** (`.claude/commands/setup.md`):

```markdown
# Setup Development Environment

Please perform the following setup tasks:

1. Install dependencies: `npm install`
2. Create environment file from template: `cp .env.example .env`
3. Run database migrations: `npm run migrate`
4. Start development server: `npm run dev`
5. Open browser to localhost:3000

Arguments: $ARGUMENTS
```

**Code Review** (`.claude/commands/review.md`):

```markdown
# Comprehensive Code Review

Analyze the provided code changes and provide feedback on:

1. **Security**: Check for potential vulnerabilities
2. **Performance**: Identify optimization opportunities
3. **Maintainability**: Assess code structure and clarity
4. **Testing**: Suggest test coverage improvements
5. **Best Practices**: Ensure adherence to project standards

Focus areas: $ARGUMENTS
```

**Bug Triage** (`.claude/commands/bug-triage.md`):

```markdown
# Bug Triage and Analysis

For the reported bug: $ARGUMENTS

1. Use `gh issue view` to get complete issue details
2. Reproduce the issue locally if possible
3. Analyze relevant code sections
4. Identify root cause
5. Propose solution with implementation plan
6. Estimate effort and impact
7. Suggest appropriate priority level
```

### Advanced Command Patterns

**Multi-Step Workflow** (`.claude/commands/feature.md`):

```markdown
# Complete Feature Implementation

For feature: $ARGUMENTS

## Phase 1: Planning
1. Create feature branch: `git checkout -b feature/$ARGUMENTS`
2. Review requirements and create implementation plan
3. Update project documentation

## Phase 2: Implementation
1. Write failing tests first (TDD approach)
2. Implement core functionality
3. Add error handling and edge cases

## Phase 3: Quality Assurance
1. Run full test suite
2. Perform security review
3. Check performance impact
4. Update CHANGELOG.md

## Phase 4: Deployment
1. Create pull request with detailed description
2. Request code review
3. Deploy to staging for testing
4. Monitor metrics and logs
```

Commands in `.claude/commands/` are automatically shared when team members clone your repository.

---

## Part 4: CLAUDE.md — The Context Configuration Master File

The `CLAUDE.md` file is automatically loaded into Claude's context when you start a session.

### Ultimate CLAUDE.md Template

```markdown
# Project Overview

## Architecture
- **Frontend**: Next.js 14 with TypeScript
- **Backend**: Node.js with Express
- **Database**: PostgreSQL with Prisma ORM
- **Authentication**: NextAuth.js
- **Deployment**: Vercel (frontend), Railway (backend)

## Key Commands
- `npm run dev` — Start development servers
- `npm run build` — Build for production
- `npm run test` — Run test suite
- `npm run lint` — Run ESLint
- `npm run type-check` — TypeScript type checking

## Code Standards
- Use TypeScript strict mode
- Prefer functional components over class components
- Write descriptive variable names (no single letters except loops)
- Add JSDoc comments for public functions
- Follow clean architecture principles
- Keep components under 200 lines
- Use custom hooks for complex state logic

## Testing Guidelines
- Write tests using Jest and React Testing Library
- Aim for 80% code coverage minimum
- Include edge cases and error scenarios
- Test user interactions, not implementation details
- Mock external dependencies

## Security Requirements
- Validate all user inputs
- Use parameterized queries for database access
- Implement proper CSRF protection
- Follow OWASP security guidelines
- Never log sensitive information

## Database Schema Notes
- Users table: id, email, name, created_at, updated_at
- Posts table: id, user_id, title, content, published, created_at
- Comments table: id, post_id, user_id, content, created_at

## API Endpoints
- POST /api/auth/signin — User authentication
- GET /api/posts — List all posts
- POST /api/posts — Create new post
- GET /api/posts/[id] — Get specific post
- PUT /api/posts/[id] — Update post
- DELETE /api/posts/[id] — Delete post

## Environment Variables
- DATABASE_URL — PostgreSQL connection string
- NEXTAUTH_SECRET — Authentication secret
- NEXTAUTH_URL — Base URL for auth callbacks

## Deployment Process
1. Run tests and type checking
2. Build application
3. Deploy to staging environment
4. Run integration tests
5. Deploy to production
6. Monitor error rates and performance

## Common Issues and Solutions
- **TypeScript errors**: Run `npm run type-check` to identify issues
- **Build failures**: Check for missing dependencies or env vars
- **Database connection**: Verify DATABASE_URL format and permissions

## Team Preferences
- Use conventional commits for better changelog generation
- Create feature branches from `develop`
- Require PR reviews for `main` branch
- Tag releases with semantic versioning
```

### Specialised CLAUDE.md Sections

**For API Projects:**

```markdown
## API Design Standards
- Use RESTful principles
- Implement proper HTTP status codes
- Add request/response examples in OpenAPI spec
- Use consistent error response format
- Implement rate limiting
- Add API versioning strategy
```

**For Frontend Projects:**

```markdown
## UI/UX Guidelines
- Follow design system components
- Implement responsive design (mobile-first)
- Add proper ARIA labels for accessibility
- Use semantic HTML elements
- Optimize for Core Web Vitals
```

**For DevOps/Infrastructure:**

```markdown
## Infrastructure Notes
- **Cloud Provider**: AWS
- **Container Registry**: ECR
- **Orchestration**: ECS with Fargate
- **Database**: RDS PostgreSQL
- **Cache**: ElastiCache Redis
- **Monitoring**: CloudWatch + DataDog
- **Secrets**: AWS Secrets Manager
```

---

## Part 5: Headless Mode and Automation Mastery

The `-p` flag unlocks powerful automation capabilities.

### Basic Headless Operations

```bash
# Quick file analysis
claude -p "How many TypeScript files are in this project?"

# Code quality check
claude -p "Review the latest commit for potential issues"

# Automated documentation
claude -p "Generate API documentation for all endpoint files"
```

### CI/CD Integration

```yaml
# GitHub Actions workflow
name: Claude Code Review
on: [pull_request]
jobs:
  review:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Claude Code Review
        run: |
          claude -p "Review this PR for security vulnerabilities and performance issues" \
            --output-format json > review-results.json
```

### Pre-commit Hooks

```bash
#!/bin/bash
# .git/hooks/pre-commit
changed_files=$(git diff --cached --name-only --diff-filter=ACM)
if [ -n "$changed_files" ]; then
    claude -p "Review these changed files for issues: $changed_files" \
        --output-format stream-json
fi
```

### Automated Code Generation

```bash
# Generate test files for new components
find src/components -name "*.tsx" -newer .last-test-gen | while read file; do
    claude -p "Generate comprehensive Jest tests for this React component: $file" \
        --output-format json > "${file%.tsx}.test.tsx"
done
touch .last-test-gen
```

### Output Format Options

```bash
# JSON output for programmatic processing
claude -p "Count all TODO comments" --output-format json

# Stream JSON for real-time processing
claude -p "Monitor this log file for errors" --output-format stream-json

# Plain text (default)
claude -p "Explain this function" --output-format text
```

---

## Part 6: Advanced CLI Flags and Configuration

### Essential CLI Flags

```bash
claude --dangerously-skip-permissions    # Skip all permission prompts (use with caution)
claude --mcp-debug                       # Enable MCP debugging
claude --config-dir ~/.my-claude-config  # Custom config directory
claude --model claude-3-opus-20240229    # Use specific model

# Environment variable flags
MCP_TIMEOUT=30 claude                    # Custom MCP timeout
MAX_MCP_OUTPUT_TOKENS=50000 claude       # Increase MCP token limit
CLAUDE_CODE_SHELL_PREFIX="time" claude   # Shell command prefix
```

### Global Settings (`~/.claude/settings.json`)

```json
{
  "defaultModel": "claude-3-sonnet-20240229",
  "autoAcceptPermissions": false,
  "maxOutputTokens": 4096,
  "hooks": {
    "SessionStart": [{
      "hooks": [{
        "type": "command",
        "command": "echo 'Welcome back to Claude Code!'"
      }]
    }]
  },
  "mcpServers": {
    "github": {
      "command": "npx",
      "args": ["@modelcontextprotocol/server-github"]
    }
  }
}
```

### Project Settings (`.claude/settings.json`)

```json
{
  "projectName": "MyAwesomeProject",
  "defaultBranch": "main",
  "testCommand": "npm test",
  "lintCommand": "npm run lint",
  "buildCommand": "npm run build",
  "hooks": {
    "PostToolUse": [{
      "matcher": "Edit",
      "hooks": [{
        "type": "command",
        "command": "npm run lint --fix"
      }]
    }]
  }
}
```

---

## Part 7: Git Integration Superpowers

### Intelligent Branch Management

```bash
# Claude understands Git context automatically
claude "Create a feature branch for user authentication, implement the login component, and set up the API endpoint"

# Smart commit messages
claude "Commit these changes with an appropriate conventional commit message"

# Complex Git operations
claude "Rebase the current branch onto main, resolve any conflicts, and force push"
```

### Git History Analysis

```bash
claude "What changes were made to the authentication system in the last 3 months?"
claude "Who has been working on the user management features?"
claude "Why was the payment processing logic moved to a separate service? Check git history for context."
```

### Release Management

```bash
# Automated release process
claude "Generate release notes from commits since last tag, bump version in package.json, create git tag, and push"

# Hotfix workflow
claude "Create hotfix branch from main, apply the fix for issue #456, and create emergency PR"
```

---

## Part 8: IDE Extensions and Integrations

### VS Code Integration

```jsonc
// .vscode/tasks.json
{
  "version": "2.0.0",
  "tasks": [
    {
      "label": "Claude Review",
      "type": "shell",
      "command": "claude",
      "args": ["-p", "Review the currently open file for improvements"],
      "group": "build",
      "presentation": {
        "echo": true,
        "reveal": "always",
        "focus": false,
        "panel": "new"
      }
    }
  ]
}
```

```jsonc
// .vscode/keybindings.json — Custom keyboard shortcut
[
  {
    "key": "ctrl+shift+c",
    "command": "workbench.action.terminal.sendSequence",
    "args": {
      "text": "claude -p \"Review current file\"\n"
    }
  }
]
```

### JetBrains Integration

Set up as an external tool in IDE settings with `claude` as the program, `-p "Analyze the current file"` as arguments, and `$ProjectFileDir$` as the working directory.

---

## Part 9: Custom Agents and Sub-Agents

### Creating Custom Agents

**Database Expert** (`.claude/agents/db-expert.md`):

```markdown
# Database Expert Agent

You are a specialized database expert agent focused on:

## Expertise Areas
- Query optimization and performance tuning
- Schema design and normalization
- Index strategy and analysis
- Migration planning and execution
- Security and access control

## Response Format
Always provide:
1. Analysis summary
2. Specific recommendations
3. Implementation steps
4. Performance impact assessment
5. Risk evaluation
```

**Security Auditor** (`.claude/agents/security.md`):

```markdown
# Security Auditor Agent

Specialized in application security analysis and vulnerability assessment.

## Security Checklist
- [ ] Input validation and sanitization
- [ ] Authentication and authorization
- [ ] Data encryption (at rest and in transit)
- [ ] SQL injection prevention
- [ ] XSS protection
- [ ] CSRF mitigation
- [ ] Dependency vulnerability scan
- [ ] Secrets management
- [ ] Error handling (no sensitive info leakage)
- [ ] Access control implementation

Always provide severity ratings and remediation steps.
```

### Invoking Custom Agents

```bash
claude "@db-expert analyze the performance of our user queries"
claude "@security audit the authentication system for vulnerabilities"
```

### Sub-Agent Coordination

```bash
# Multi-agent workflow
claude "Use @db-expert to optimize our queries, then @security to audit the changes, then @frontend to update the UI accordingly"
```

---

## Part 10: Advanced Security and Permissions

### Granular Permission Control

```json
{
  "permissions": {
    "allowedCommands": ["git", "npm", "yarn", "pnpm"],
    "blockedCommands": ["rm", "sudo", "chmod 777"],
    "allowedDirectories": ["./src", "./tests", "./docs"],
    "blockedDirectories": ["./node_modules", "./.env"],
    "requireConfirmation": ["git push", "npm publish"]
  }
}
```

### File Protection via Hooks

```json
{
  "hooks": {
    "PreToolUse": [{
      "matcher": "Edit|Write",
      "hooks": [{
        "type": "command",
        "command": "if [[ \"$CLAUDE_FILE_PATHS\" == *\".env\"* ]]; then echo 'Cannot edit .env file' && exit 2; fi"
      }]
    }]
  }
}
```

### Enterprise Audit Logging

```json
{
  "hooks": {
    "PreToolUse": [{
      "matcher": "*",
      "hooks": [{
        "type": "command",
        "command": "echo \"$(date): Tool ${CLAUDE_TOOL_NAME} executed by ${USER}\" >> /var/log/claude-audit.log"
      }]
    }]
  }
}
```

---

## Part 11: Performance Optimization and Monitoring

### Context Management

```bash
claude "/clear"     # Clear context for fresh start
claude "/compact"   # Compress long sessions
claude "/usage"     # Monitor token usage
```

### Session Optimization Tips

- Load only relevant context — reference specific files rather than entire directories
- Use `/compact` when context reaches 80%+ capacity
- Start fresh sessions for new tasks

### Custom Monitoring Hooks

```json
{
  "hooks": {
    "Stop": [{
      "hooks": [{
        "type": "command",
        "command": "python ~/.claude/hooks/track-usage.py"
      }]
    }]
  }
}
```

---

## Part 12: Third-Party Tools and Extensions

### Essential Community Tools

```bash
# ClaudeKit — Advanced CLI toolkit with 20+ sub-agents
npm install -g claudekit

# Claude Squad — Multi-agent management
npm install -g claude-squad
claude-squad start --agents 3 --workspaces ./project1,./project2,./project3

# TSK — Parallel development in Docker sandboxes
tsk delegate "Implement user auth" "Add payments" "Create admin dashboard"
```

---

## Part 13: Debugging and Troubleshooting

### Built-in Debugging

```bash
claude "/doctor"          # Health check
claude --mcp-debug        # Debug MCP connections
CLAUDE_DEBUG=1 claude     # Verbose logging
claude config list        # Check configuration
```

### Custom Debugging Workflows

```bash
# Automatic error investigation
claude "Analyze the error logs, identify root cause, and propose a fix: $(tail -50 error.log)"

# Performance profiling
claude "Profile the application, identify bottlenecks, and suggest optimizations: $(npm run profile)"
```

---

## Part 14: Advanced Workflow Patterns

### Full-Stack Feature Workflow

```bash
# 1. Plan
claude "Create feature branch 'user-notifications', analyze requirements from issue #234, and create implementation plan"

# 2. Implement
claude "Implement the notification system with full test coverage, following our coding standards"

# 3. Review
claude "@security audit the notification system, then @performance optimize for scale"

# 4. Ship
claude "Update API docs, create user guide, and deploy to staging with monitoring"
```

### Emergency Hotfix Pattern

```bash
claude "Create hotfix branch from main, implement fix for critical bug #456, run emergency test suite, create PR with expedited review requirements"
```

---

## Part 15: Future-Proofing — Custom MCP Servers

```javascript
// custom-mcp-server.js
import { Server } from '@modelcontextprotocol/sdk/server/index.js';

const server = new Server({
  name: "custom-development-server",
  version: "1.0.0"
});

server.addTool("analyze-performance", async (args) => {
  // Custom performance analysis logic
});
```

### Claude Code as a Service (Docker)

```dockerfile
FROM node:18-alpine
RUN npm install -g claude-code
COPY entrypoint.sh /
ENTRYPOINT ["/entrypoint.sh"]
```

### API Wrapper

```typescript
import { spawn } from 'child_process';

export class ClaudeCodeAPI {
  async executeCommand(prompt: string): Promise<string> {
    return new Promise((resolve, reject) => {
      const claude = spawn('claude', ['-p', prompt, '--output-format', 'json']);
      let output = '';
      claude.stdout.on('data', (data) => { output += data.toString(); });
      claude.on('close', (code) => {
        code === 0 ? resolve(output) : reject(new Error(`Exit code: ${code}`));
      });
    });
  }
}
```

---

## Quick Implementation Checklist

1. Set up **hooks** for your most common workflows
2. Install essential **MCP servers** for your tech stack
3. Create **custom slash commands** for repetitive tasks
4. Configure your **CLAUDE.md** with project context
5. Implement **headless automation** for CI/CD
6. Set up **custom agents** for specialised tasks
7. Configure **security and permissions** appropriately
8. Install **community tools** that enhance your workflow

---

*The developers who master these advanced Claude Code features will ship faster, write better code, and handle complex tasks that would take others days or weeks. Start with the features that solve your biggest pain points, then gradually expand your toolkit.*
