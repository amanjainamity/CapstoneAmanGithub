# Git Setup & Pull Request Creation Guide

**Project:** Student Registration System  
**User Story:** US-002 — Administrator Views and Searches Student Records  
**Status:** Ready for Git Initialization and PR Creation

---

## 🔴 Current Status

✅ Code complete (3 files modified)  
✅ Tests passing (9/9)  
✅ Code review approved (9/10)  
✅ Verification complete (PASS)  
❌ Git repository not initialized  
❌ Git not installed on system  

---

## Prerequisites

To create the pull request, you need:

1. **Git** — Version control system
2. **GitHub CLI (gh)** — Optional but recommended for PR creation
3. **GITHUB_TOKEN** — GitHub personal access token for authentication

---

## Step 1: Install Git (Windows)

### Option A: Using Chocolatey (Recommended)

```powershell
# Open PowerShell as Administrator
choco install git -y
```

### Option B: Using Windows Package Manager (winget)

```powershell
winget install Git.Git
```

### Option C: Manual Download

Download from: https://git-scm.com/download/win

---

## Step 2: Install GitHub CLI (Optional but Recommended)

```powershell
# Using Chocolatey
choco install gh -y

# OR using winget
winget install GitHub.cli
```

---

## Step 3: Configure Git

After installing git, configure it with your GitHub credentials:

```powershell
# Set your name and email
git config --global user.name "Aman Jain"
git config --global user.email "your-email@example.com"

# Verify configuration
git config --global --list
```

---

## Step 4: Initialize Git Repository

```powershell
# Navigate to project directory
cd 'c:\Users\aman_jain3\Desktop\Base Project\CapstoneAmanGithub\student-registration-system'

# Initialize git repository
git init

# Add all files
git add .

# Create initial commit
git commit -m "initial: project scaffold"

# Add GitHub remote (replace with your repo URL)
git remote add origin https://github.com/aman-jain/student-registration-system.git

# Set main as default branch
git branch -M main

# Push to remote (will fail if token not set - see Step 5)
git push -u origin main
```

---

## Step 5: Set Up GitHub Authentication

### Option A: Using GITHUB_TOKEN Environment Variable (Recommended)

```powershell
# Set environment variable (temporary - for current session only)
$env:GITHUB_TOKEN = "ghp_your_token_here"

# OR set persistent environment variable
[Environment]::SetEnvironmentVariable("GITHUB_TOKEN", "ghp_your_token_here", "User")

# Verify
$env:GITHUB_TOKEN
```

### Option B: Using GitHub CLI Authentication

```powershell
# Authenticate with GitHub
gh auth login

# Select: GitHub.com
# Select: HTTPS
# Paste your GitHub token when prompted
# Select: Authenticate Git with GitHub credentials (Yes)
```

### Option C: Create GitHub Token

1. Go to: https://github.com/settings/tokens
2. Click "Generate new token (classic)"
3. Set scopes:
   - ✅ repo (full control)
   - ✅ workflow (manage workflows)
4. Copy token (starts with `ghp_`)
5. Set as environment variable (see Option A)

---

## Step 6: Create Pull Request

### Method A: Using GitHub CLI (Recommended)

```powershell
# Navigate to project
cd 'c:\Users\aman_jain3\Desktop\Base Project\CapstoneAmanGithub\student-registration-system'

# Create feature branch
git checkout -b feat/us-002-admin-search-enhancement

# Stage modified files
git add database.py app.py tests/test_smoke.py

# Create commit
git commit -m "feat(search): implement US-002 admin search enhancement

- Extend search coverage: 6 columns (first_name, last_name, email, course, phone, DOB)
- Add input validation: truncate search to 200 chars (DoS prevention)
- Expand test suite: 9 new tests covering all search columns and edge cases

Closes all design review risks:
  - RISK-001: Input length cap added
  - RISK-003: Parameter count verified via tests
  - RISK-004: Test coverage expanded for new columns
  - RISK-002: Cross-column match limitation documented

All acceptance criteria satisfied.
All tests pass (9/9).
Code review score: 9/10 (APPROVED)."

# Push to remote
git push -u origin feat/us-002-admin-search-enhancement

# Create draft PR
gh pr create --draft `
  --base main `
  --head feat/us-002-admin-search-enhancement `
  --title "feat(search): US-002 Search Enhancements" `
  --body-file .github/us002-pr-description.md
```

### Method B: Using Git Push Only (No gh CLI)

```powershell
# Navigate to project
cd 'c:\Users\aman_jain3\Desktop\Base Project\CapstoneAmanGithub\student-registration-system'

# Create feature branch
git checkout -b feat/us-002-admin-search-enhancement

# Stage modified files
git add database.py app.py tests/test_smoke.py

# Create commit (same message as above)
git commit -m "feat(search): implement US-002 admin search enhancement ..."

# Push to remote
git push -u origin feat/us-002-admin-search-enhancement

# Then manually create PR on GitHub:
# 1. Go to: https://github.com/aman-jain/student-registration-system/pulls
# 2. Click "New Pull Request"
# 3. Select: feat/us-002-admin-search-enhancement → main
# 4. Copy content from .github/us002-pr-description.md into PR description
# 5. Check "Draft" option
# 6. Click "Create Pull Request"
```

---

## Step 7: Verify PR Creation

After creating the PR:

1. ✅ Visit: https://github.com/aman-jain/student-registration-system/pulls
2. ✅ Confirm PR appears in draft status
3. ✅ Verify base branch is `main`
4. ✅ Verify head branch is `feat/us-002-admin-search-enhancement`
5. ✅ Confirm all 3 files show as modified:
   - database.py
   - app.py
   - tests/test_smoke.py

---

## Post-PR Approval Workflow

Once PR is approved by human reviewer:

```powershell
# Convert from draft to ready for review
gh pr ready <PR_NUMBER>

# OR manually on GitHub: Click "Ready for Review" button

# After final approval, merge:
gh pr merge <PR_NUMBER> --merge

# OR manually on GitHub: Click "Merge pull request" button

# Cleanup local branch
git checkout main
git pull origin main
git branch -d feat/us-002-admin-search-enhancement

# Cleanup remote branch
git push origin --delete feat/us-002-admin-search-enhancement
```

---

## Troubleshooting

### ❌ "git: command not found"
**Solution:** Install Git (see Step 1)

### ❌ "Authentication failed"
**Solution:** Set GITHUB_TOKEN environment variable (see Step 5)

### ❌ "remote repository not found"
**Solution:** Verify GitHub repo URL and ensure remote is added correctly
```powershell
git remote -v
git remote add origin https://github.com/aman-jain/student-registration-system.git
```

### ❌ "fatal: not a git repository"
**Solution:** Initialize git repository (see Step 4)

### ❌ "gh: command not found"
**Solution:** Install GitHub CLI (see Step 2) or use Method B to create PR manually

---

## Quick Reference Commands

```powershell
# Initialize repository
git init
git add .
git commit -m "initial: project scaffold"
git remote add origin <REPO_URL>
git push -u origin main

# Create and push feature branch
git checkout -b feat/us-002-admin-search-enhancement
git add database.py app.py tests/test_smoke.py
git commit -m "feat(search): implement US-002 admin search enhancement"
git push -u origin feat/us-002-admin-search-enhancement

# Create draft PR (gh CLI required)
gh pr create --draft \
  --base main \
  --head feat/us-002-admin-search-enhancement \
  --title "feat(search): US-002 Search Enhancements" \
  --body-file .github/us002-pr-description.md

# Merge PR (after approval)
gh pr ready <PR_NUMBER>
gh pr merge <PR_NUMBER> --merge
```

---

## Environment Variables

### For Current Session Only

```powershell
$env:GITHUB_TOKEN = "ghp_your_token_here"
```

### Persistent (Survives Restart)

```powershell
[Environment]::SetEnvironmentVariable("GITHUB_TOKEN", "ghp_your_token_here", "User")
$env:GITHUB_TOKEN = "ghp_your_token_here"  # Also set for current session
```

### Verify

```powershell
$env:GITHUB_TOKEN  # Should display your token
```

---

## Next Steps

1. ✅ Install Git (Step 1)
2. ✅ Install GitHub CLI (Step 2) — Optional but recommended
3. ✅ Configure Git (Step 3)
4. ✅ Initialize Git Repository (Step 4)
5. ✅ Set Up GitHub Authentication (Step 5)
6. ✅ Create Pull Request (Step 6)
7. ✅ Verify PR Creation (Step 7)

---

## Support

**PR Description Location:** `.github/us002-pr-description.md`  
**GitHub Config:** `.github/github-config.yml`  
**Repository:** https://github.com/aman-jain/student-registration-system  

---

**Status:** Ready for PR creation after completing steps above.
