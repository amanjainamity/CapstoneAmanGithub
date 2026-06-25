#!/usr/bin/env pwsh
# GitHub Authentication Setup Script for Pull Request Agent
# This script configures GitHub token, git remote, and gh CLI authentication

param(
    [string]$Token = "",
    [string]$Owner = "aman-jain",
    [string]$Repo = "student-registration-system",
    [switch]$Help
)

$ErrorActionPreference = "Stop"

function Show-Help {
    Write-Host @"
GitHub Pull Request Agent - Setup Script

Usage: .\setup-github-auth.ps1 [options]

Options:
  -Token <token>         GitHub personal access token (ghp_...)
  -Owner <username>      GitHub username or org (default: aman-jain)
  -Repo <repo-name>      Repository name (default: student-registration-system)
  -Help                  Show this help message

Examples:
  # Interactive mode (will prompt for token)
  .\setup-github-auth.ps1

  # With token provided
  .\setup-github-auth.ps1 -Token "ghp_your_token" -Owner "aman-jain" -Repo "student-registration-system"

Environment Variables:
  GITHUB_TOKEN          GitHub personal access token (will be set/updated)
  GH_HOST               GitHub hostname (auto-set to github.com)

Prerequisites:
  - GitHub CLI (gh) should be installed
  - Git should be installed
  - Must be in project root directory

"@
    exit 0
}

if ($Help) {
    Show-Help
}

Write-Host "════════════════════════════════════════════════════════════════" -ForegroundColor Cyan
Write-Host "GitHub Pull Request Agent - Authentication Setup" -ForegroundColor Cyan
Write-Host "════════════════════════════════════════════════════════════════" -ForegroundColor Cyan
Write-Host ""

# Step 1: Get GitHub Token
Write-Host "[Step 1/5] GitHub Token" -ForegroundColor Yellow

if ($Token) {
    Write-Host "✓ Token provided via -Token parameter" -ForegroundColor Green
} else {
    Write-Host "Enter your GitHub Personal Access Token (ghp_...)"
    Write-Host "Get one at: https://github.com/settings/tokens" -ForegroundColor Cyan
    Write-Host ""
    $Token = Read-Host "GitHub Token" -AsSecureString
    $Token = [Runtime.InteropServices.Marshal]::PtrToStringAuto(
        [Runtime.InteropServices.Marshal]::SecureStringToCoTaskMemUnicode($Token)
    )
}

if (-not $Token.StartsWith("ghp_")) {
    Write-Host "✗ Invalid token format (should start with 'ghp_')" -ForegroundColor Red
    exit 1
}

Write-Host "✓ Token format valid" -ForegroundColor Green
Write-Host ""

# Step 2: Set Environment Variable
Write-Host "[Step 2/5] Set Environment Variable" -ForegroundColor Yellow

$currentToken = [Environment]::GetEnvironmentVariable("GITHUB_TOKEN", "User")
if ($currentToken -eq $Token) {
    Write-Host "✓ GITHUB_TOKEN already set correctly" -ForegroundColor Green
} else {
    [Environment]::SetEnvironmentVariable("GITHUB_TOKEN", $Token, "User")
    Write-Host "✓ Set GITHUB_TOKEN in User environment" -ForegroundColor Green
}

# Set for current session
$env:GITHUB_TOKEN = $Token

Write-Host ""

# Step 3: Verify Git Repository
Write-Host "[Step 3/5] Verify Git Repository" -ForegroundColor Yellow

$repoUrl = "https://github.com/$Owner/$Repo.git"
$remoteUrl = git config --get remote.origin.url 2>$null

if ($remoteUrl -eq $repoUrl) {
    Write-Host "✓ Git remote already configured: $remoteUrl" -ForegroundColor Green
} else {
    if ($remoteUrl) {
        Write-Host "Updating remote URL..." -ForegroundColor Gray
        git remote set-url origin $repoUrl
    } else {
        Write-Host "Adding git remote..." -ForegroundColor Gray
        git remote add origin $repoUrl
    }
    Write-Host "✓ Git remote configured: $repoUrl" -ForegroundColor Green
}

Write-Host ""

# Step 4: Configure GitHub CLI
Write-Host "[Step 4/5] Configure GitHub CLI" -ForegroundColor Yellow

try {
    $ghStatus = gh auth status 2>&1
    if ($LASTEXITCODE -eq 0) {
        Write-Host "✓ GitHub CLI authenticated" -ForegroundColor Green
    } else {
        Write-Host "GitHub CLI needs authentication..." -ForegroundColor Gray
        gh auth login --with-token <<< $Token
        Write-Host "✓ GitHub CLI authenticated with token" -ForegroundColor Green
    }
} catch {
    Write-Host "⚠ GitHub CLI not found. Install from: https://cli.github.com" -ForegroundColor Yellow
    Write-Host "  Continuing without gh CLI (git operations will still work)" -ForegroundColor Yellow
}

Write-Host ""

# Step 5: Test Connection
Write-Host "[Step 5/5] Test GitHub Connection" -ForegroundColor Yellow

try {
    $userInfo = gh api user --jq '.login'
    Write-Host "✓ GitHub API accessible" -ForegroundColor Green
    Write-Host "✓ Authenticated as: $userInfo" -ForegroundColor Green
} catch {
    Write-Host "⚠ Could not verify GitHub connection (may retry during PR creation)" -ForegroundColor Yellow
}

Write-Host ""
Write-Host "════════════════════════════════════════════════════════════════" -ForegroundColor Cyan
Write-Host "✓ GitHub Authentication Setup Complete" -ForegroundColor Green
Write-Host "════════════════════════════════════════════════════════════════" -ForegroundColor Cyan
Write-Host ""
Write-Host "Next Steps:" -ForegroundColor Cyan
Write-Host "  1. Verify token has these scopes: repo, workflow, admin:org_hook" -ForegroundColor Gray
Write-Host "  2. Run: pull-request-agent to create a PR" -ForegroundColor Gray
Write-Host "  3. Check .github/github-config.yml to verify repository settings" -ForegroundColor Gray
Write-Host ""
