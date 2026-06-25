# GitHub Authentication & Configuration Guide

This guide explains how to configure GitHub access for the Pull Request Agent.

## Quick Start

### Windows (PowerShell)
```powershell
cd .github
.\setup-github-auth.ps1
```

### Linux / macOS (Bash)
```bash
cd .github
chmod +x setup-github-auth.sh
./setup-github-auth.sh
```

## Manual Setup

### Step 1: Create GitHub Personal Access Token

1. Go to GitHub Settings: https://github.com/settings/tokens
2. Click **"Generate new token"** → **"Generate new token (classic)"**
3. Give it a name (e.g., `pull-request-agent`)
4. Select scopes:
   - ✅ `repo` - Full control of private repositories
   - ✅ `workflow` - Update GitHub Action workflows
   - ✅ `admin:org_hook` - Full control of hooks (if using org)
5. Click **"Generate token"**
6. **Copy the token immediately** (you won't see it again)
7. Save securely (password manager, etc.)

### Step 2: Set GitHub Token Environment Variable

#### Windows (PowerShell) - Permanent
```powershell
[Environment]::SetEnvironmentVariable("GITHUB_TOKEN", "ghp_xxxxxxxxxxxxx", "User")
$env:GITHUB_TOKEN = "ghp_xxxxxxxxxxxxx"
```

#### Windows (PowerShell) - Temporary (Current Session Only)
```powershell
$env:GITHUB_TOKEN = "ghp_xxxxxxxxxxxxx"
```

#### Linux/macOS - Permanent (Add to ~/.bashrc or ~/.zshrc)
```bash
echo 'export GITHUB_TOKEN="ghp_xxxxxxxxxxxxx"' >> ~/.bashrc
source ~/.bashrc
```

#### Linux/macOS - Temporary (Current Session Only)
```bash
export GITHUB_TOKEN="ghp_xxxxxxxxxxxxx"
```

### Step 3: Verify Environment Variable

**Windows (PowerShell):**
```powershell
$env:GITHUB_TOKEN
# Should output your token
```

**Linux/macOS (Bash):**
```bash
echo $GITHUB_TOKEN
# Should output your token
```

### Step 4: Configure Git Remote

```bash
git remote add origin https://github.com/aman-jain/student-registration-system.git
# OR if already exists:
git remote set-url origin https://github.com/aman-jain/student-registration-system.git

# Verify:
git remote -v
```

### Step 5: Configure GitHub CLI (gh)

If GitHub CLI is installed:

```bash
# Check status
gh auth status

# If not authenticated, login:
gh auth login
# Follow prompts, select GitHub.com, HTTPS, authenticate with web browser OR token
```

### Step 6: Test Connection

```bash
# Test GitHub API access
gh api user --jq '.login'
# Should output your GitHub username

# Test git push with token (dummy, don't actually push)
git ls-remote origin HEAD
# Should show remote branches
```

## GitHub Configuration File

Edit `.github/github-config.yml` to customize:

```yaml
repository:
  owner: "aman-jain"                    # Your GitHub username
  name: "student-registration-system"   # Repository name
  url: "https://github.com/..."         # GitHub URL
  local_path: "."                       # Local git path
  default_branch: "main"                # Target branch for PRs

authentication:
  method: "env_var"                     # Use environment variable (recommended)
  token_env_var: "GITHUB_TOKEN"         # Name of env var

gh_cli:
  enabled: true                         # Use GitHub CLI for PRs
```

## Troubleshooting

### Error: "GITHUB_TOKEN not set"

**Fix:** Ensure environment variable is set:
```bash
echo $GITHUB_TOKEN  # Should output token, not empty
```

If empty, export it again:
```bash
export GITHUB_TOKEN="ghp_your_token"
```

### Error: "Invalid authentication credentials"

**Possible causes:**
1. Token expired or revoked
2. Token doesn't have required scopes
3. Token is malformed

**Fix:** Create a new token with correct scopes (see Step 1 above)

### Error: "GitHub CLI not found"

**Fix:** Install GitHub CLI:
- Windows: `winget install GitHub.cli`
- macOS: `brew install gh`
- Linux: https://github.com/cli/cli/blob/trunk/docs/install_linux.md

Note: Agent will still work with just git, but gh CLI makes PR creation easier.

### Error: "Remote URL doesn't match config"

**Fix:** Update git remote to match config:
```bash
git remote set-url origin https://github.com/aman-jain/student-registration-system.git
```

### Error: "Push rejected - insufficient permissions"

**Possible causes:**
1. Token doesn't have `repo` scope
2. Token is for a different account than the repo owner
3. Repository access was revoked

**Fix:** Create a new token with correct scopes and ensure you're the repo owner

## Using Token in Git Commands

The agent automatically uses the GITHUB_TOKEN in:
1. **Push operations**: `git push` reads token from environment
2. **Pull operations**: `git pull` reads token from environment
3. **PR creation**: `gh pr create` uses token via gh CLI

Example - Manual push with token:
```bash
# Uses GITHUB_TOKEN automatically
git push -u origin feat/my-feature

# OR explicit token in URL (not recommended)
git push -u origin feat/my-feature \
  --config http.extraHeader="Authorization: Bearer $GITHUB_TOKEN"
```

## Security Best Practices

1. **Never commit tokens** to git
2. **Use environment variables** instead of hardcoding in config
3. **Rotate tokens** regularly (GitHub recommends every 90 days)
4. **Limit scopes** - only grant necessary permissions
5. **Revoke old tokens** when creating new ones
6. **Use separate tokens** for different apps/machines if possible
7. **Store securely** in password manager or CI/CD secrets

## Running the Pull Request Agent

Once setup is complete:

```bash
# Activate Python environment (if needed)
python -m venv venv
source venv/bin/activate  # Linux/macOS
# OR
venv\Scripts\activate     # Windows

# Run pull request agent
pull-request-agent
# OR manually invoke agent workflow
```

The agent will:
1. Load `.github/github-config.yml`
2. Verify GITHUB_TOKEN exists
3. Authenticate with GitHub
4. Proceed with PR workflow

## Additional Resources

- GitHub Docs: https://docs.github.com/authentication
- Personal Access Tokens: https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/creating-a-personal-access-token
- GitHub CLI Docs: https://cli.github.com/manual
- Git Documentation: https://git-scm.com/doc
