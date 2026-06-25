# Pull Request Agent - GitHub Integration Guide

This document explains how the Pull Request Agent reads repository information and uses GitHub tokens for authentication.

## Overview

```
┌─────────────────────────────────────────────────────────────┐
│   Pull Request Agent Execution Flow                         │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  Phase 0: Load & Auth                                       │
│  ├─ Read .github/github-config.yml                         │
│  ├─ Extract repo: owner, name, url, local_path            │
│  ├─ Extract auth: token_env_var name (GITHUB_TOKEN)       │
│  ├─ Check environment: $GITHUB_TOKEN set?                 │
│  ├─ Verify git remote: origin → correct URL              │
│  └─ Auth with gh CLI if enabled                           │
│                   ↓                                        │
│  Phase 1-5: Generate & Commit                              │
│  ├─ Verify code changes                                    │
│  ├─ Generate PR description                                │
│  ├─ Create feature branch                                  │
│  ├─ Stage & commit files                                   │
│  └─ Push to remote (uses $GITHUB_TOKEN)                   │
│                   ↓                                        │
│  Phase 6: Create PR & Approve                              │
│  ├─ Create draft PR (uses gh CLI + token)                 │
│  ├─ Request human approval                                 │
│  ├─ Merge to main (uses token)                            │
│  └─ Cleanup branches                                       │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

## Configuration Architecture

### 1. GitHub Configuration File (`.github/github-config.yml`)

**Purpose:** Store repository details and authentication method

**Location:** `.github/github-config.yml`

**Contents:**
```yaml
repository:
  owner: "aman-jain"                          # GitHub username/org
  name: "student-registration-system"         # Repository name
  url: "https://github.com/aman-jain/student-registration-system"
  local_path: "."                             # Local git directory
  default_branch: "main"                      # PR target branch

authentication:
  method: "env_var"                           # Use env variable (recommended)
  token_env_var: "GITHUB_TOKEN"               # Env var name
```

**Who Reads It:** Phase 0 of pull-request-agent.agent.md

**Security:** No secrets stored; token referenced by env var name only

### 2. GitHub Token (Environment Variable)

**Purpose:** Authenticate all git and GitHub operations

**Environment Variable:** `GITHUB_TOKEN`

**Format:** Personal Access Token (ghp_xxxxxxxxxxxxx)

**Where It Comes From:**
1. Created at: https://github.com/settings/tokens
2. Set via: Environment variable (never committed to git)
3. Setup via: `setup-github-auth.ps1` or `setup-github-auth.sh`

**How It's Used:**
- Git push: `git push -u origin <branch>`  → uses GITHUB_TOKEN from env
- Git pull: `git pull origin main`          → uses GITHUB_TOKEN from env
- GitHub CLI: `gh pr create --draft ...`    → uses GITHUB_TOKEN from env
- Merge: `git push origin main`             → uses GITHUB_TOKEN from env

### 3. Git Configuration

**Purpose:** Link local repository to GitHub remote

**Set via:**
```bash
git remote add origin https://github.com/aman-jain/student-registration-system.git
# OR
git remote set-url origin https://github.com/aman-jain/student-registration-system.git
```

**Verified by:** Phase 0 of agent (compares against config.yml)

## Setup Process

### Quick Start (Recommended)

```bash
# Windows PowerShell
cd .github
.\setup-github-auth.ps1

# Linux/macOS Bash
cd .github
chmod +x setup-github-auth.sh
./setup-github-auth.sh
```

The setup script:
1. ✓ Prompts for GitHub token
2. ✓ Creates token at GitHub if needed
3. ✓ Sets GITHUB_TOKEN environment variable (permanent on current user)
4. ✓ Configures git remote
5. ✓ Authenticates GitHub CLI
6. ✓ Tests GitHub API connection

### Manual Setup

#### Step 1: Create GitHub Token
- Visit: https://github.com/settings/tokens
- Generate new token (classic)
- Select scopes: `repo`, `workflow`, `admin:org_hook`
- Copy token (save securely)

#### Step 2: Set Environment Variable

**Windows (PowerShell):**
```powershell
[Environment]::SetEnvironmentVariable("GITHUB_TOKEN", "ghp_token", "User")
$env:GITHUB_TOKEN = "ghp_token"
```

**Linux/macOS:**
```bash
export GITHUB_TOKEN="ghp_token"
echo 'export GITHUB_TOKEN="ghp_token"' >> ~/.bashrc  # Permanent
source ~/.bashrc
```

#### Step 3: Configure Git Remote
```bash
git remote set-url origin https://github.com/aman-jain/student-registration-system.git
```

#### Step 4: Verify Setup
```bash
# Check token
echo $GITHUB_TOKEN

# Check git remote
git remote -v

# Test GitHub API
gh api user --jq '.login'
```

## How the Agent Uses GitHub Config & Token

### Phase 0: Configuration & Authentication

```python
# Pseudo-code showing agent logic

# Step 1: Load config file
config = load_yaml('.github/github-config.yml')

# Step 2: Extract values
repo_owner = config['repository']['owner']      # "aman-jain"
repo_name = config['repository']['name']        # "student-registration-system"
repo_url = config['repository']['url']          # "https://github.com/..."
token_env_var = config['authentication']['token_env_var']  # "GITHUB_TOKEN"

# Step 3: Get token from environment
token = os.getenv(token_env_var)                # Read $GITHUB_TOKEN
if not token:
    error("GITHUB_TOKEN not set. Run: setup-github-auth.ps1")
    exit(1)

# Step 4: Verify git remote
local_remote = run("git remote get-url origin")
if local_remote != repo_url:
    error(f"Git remote mismatch: {local_remote} != {repo_url}")
    exit(1)

# Step 5: Set environment for all git operations
os.environ['GITHUB_TOKEN'] = token
os.environ['GH_HOST'] = 'github.com'

# Now all git and gh commands use the token automatically
print("✓ Configuration loaded and verified")
print("✓ Proceeding to Phase 1...")
```

### Phase 5: Push to Remote (Using Token)

```bash
# Git automatically uses GITHUB_TOKEN from environment
git push -u origin feat/sprint-1-mvp-stabilization

# Under the hood:
# - Git reads $GITHUB_TOKEN environment variable
# - Uses it to authenticate HTTPS connection to GitHub
# - Pushes branch to origin/feat/sprint-1-mvp-stabilization
```

### Phase 6: Create PR (Using GitHub CLI + Token)

```bash
# GitHub CLI uses GITHUB_TOKEN from environment
gh pr create --draft \
  --base main \
  --head feat/sprint-1-mvp-stabilization \
  --title "feat: Sprint 1 MVP Stabilization" \
  --body-file .github/pr-description.md

# Under the hood:
# - gh reads $GITHUB_TOKEN environment variable
# - Authenticates with GitHub API
# - Creates draft PR via API call
# - Returns PR URL and number
```

## File Structure

```
.github/
├── agents/
│   └── pull-request-agent.agent.md     # Agent definition (reads config in Phase 0)
├── github-config.yml                   # Repository & auth settings (NO SECRETS)
├── setup-github-auth.ps1               # Setup script for Windows
├── setup-github-auth.sh                # Setup script for Linux/macOS
├── GITHUB_SETUP.md                     # Detailed setup instructions
└── pr-description.md                   # Generated during Phase 3

Environment Variables:
├── GITHUB_TOKEN                        # GitHub personal access token (set via setup script)
└── GH_HOST                            # GitHub hostname (auto-set to github.com)

Configuration:
├── .github/github-config.yml           # Read by Phase 0
└── git remote origin                   # Verified by Phase 0
```

## Troubleshooting

### Issue: "GITHUB_TOKEN not set"

**Cause:** Environment variable not configured

**Fix:**
```powershell
# Windows
[Environment]::SetEnvironmentVariable("GITHUB_TOKEN", "ghp_token", "User")
$env:GITHUB_TOKEN = "ghp_token"

# Linux/macOS
export GITHUB_TOKEN="ghp_token"
```

### Issue: "Git remote mismatch"

**Cause:** Local git remote URL doesn't match config

**Fix:**
```bash
git remote set-url origin https://github.com/aman-jain/student-registration-system.git
```

### Issue: "Authentication failed for GitHub"

**Cause:** Invalid token or insufficient scopes

**Fix:**
1. Create new token with scopes: `repo`, `workflow`, `admin:org_hook`
2. Set `GITHUB_TOKEN=ghp_new_token`
3. Test: `gh auth status`

### Issue: "GitHub CLI not found"

**Cause:** gh CLI not installed

**Fix:**
- Windows: `winget install GitHub.cli`
- macOS: `brew install gh`
- Linux: https://github.com/cli/cli/blob/trunk/docs/install_linux.md

Note: Agent will still work with just git, but gh CLI makes PR creation easier.

## Security Best Practices

1. **Never commit tokens** → Use environment variables
2. **git-ignore .env** → Add to .gitignore
3. **Rotate tokens** → Every 90 days recommended
4. **Limit scopes** → Only grant necessary permissions
5. **Use setup script** → Automates secure configuration
6. **Store securely** → Password manager or CI/CD secrets

## Environment Variable Reference

| Variable | Purpose | Example | Source |
|----------|---------|---------|--------|
| `GITHUB_TOKEN` | GitHub authentication | `ghp_xxxxxxxxxxxxx` | Setup script or manual |
| `GH_HOST` | GitHub hostname | `github.com` | Auto-set by Phase 0 |
| `GITHUB_USER` | Current user (optional) | `aman-jain` | Auto-set by gh auth |

## Integration with CI/CD

For GitHub Actions or other CI/CD systems:

```yaml
# Example: GitHub Actions workflow
env:
  GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}

jobs:
  create-pr:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Run PR Agent
        run: |
          # Token automatically available as env var
          ./pull-request-agent
```

## Next Steps

1. Run setup script: `setup-github-auth.ps1` (Windows) or `setup-github-auth.sh` (Linux/macOS)
2. Verify setup: `echo $GITHUB_TOKEN` and `git remote -v`
3. Check config: `.github/github-config.yml` has correct owner/repo
4. Invoke agent: `pull-request-agent` to create PR

## Additional Resources

- GitHub Docs: https://docs.github.com
- GitHub CLI: https://cli.github.com
- Personal Access Tokens: https://docs.github.com/authentication/keeping-your-account-and-data-secure/creating-a-personal-access-token
- Git Documentation: https://git-scm.com/doc
