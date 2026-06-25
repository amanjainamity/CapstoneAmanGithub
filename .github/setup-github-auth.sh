#!/bin/bash
# GitHub Authentication Setup Script for Pull Request Agent
# This script configures GitHub token, git remote, and gh CLI authentication

set -e

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
CYAN='\033[0;36m'
NC='\033[0m' # No Color

# Defaults
TOKEN="${GITHUB_TOKEN:-}"
OWNER="${1:-aman-jain}"
REPO="${2:-student-registration-system}"
HELP="${3:-}"

show_help() {
    cat << EOF
GitHub Pull Request Agent - Setup Script

Usage: ./setup-github-auth.sh [owner] [repo]

Arguments:
  owner       GitHub username or org (default: aman-jain)
  repo        Repository name (default: student-registration-system)

Environment Variables:
  GITHUB_TOKEN    GitHub personal access token (will be set/updated if provided)

Examples:
  # Interactive mode (will prompt for token)
  ./setup-github-auth.sh

  # With arguments
  ./setup-github-auth.sh aman-jain student-registration-system

Prerequisites:
  - GitHub CLI (gh) should be installed
  - Git should be installed
  - Must be in project root directory

EOF
    exit 0
}

if [[ "$HELP" == "-h" || "$HELP" == "--help" ]]; then
    show_help
fi

echo -e "${CYAN}════════════════════════════════════════════════════════════════${NC}"
echo -e "${CYAN}GitHub Pull Request Agent - Authentication Setup${NC}"
echo -e "${CYAN}════════════════════════════════════════════════════════════════${NC}"
echo ""

# Step 1: Get GitHub Token
echo -e "${YELLOW}[Step 1/5] GitHub Token${NC}"

if [ -z "$TOKEN" ]; then
    echo "Enter your GitHub Personal Access Token (ghp_...)"
    echo -e "${CYAN}Get one at: https://github.com/settings/tokens${NC}"
    echo ""
    read -sp "GitHub Token: " TOKEN
    echo ""
fi

if [[ ! "$TOKEN" =~ ^ghp_ ]]; then
    echo -e "${RED}✗ Invalid token format (should start with 'ghp_')${NC}"
    exit 1
fi

echo -e "${GREEN}✓ Token format valid${NC}"
echo ""

# Step 2: Set Environment Variable
echo -e "${YELLOW}[Step 2/5] Set Environment Variable${NC}"

# Export for current session
export GITHUB_TOKEN="$TOKEN"

# Persist in shell config (optional)
if [[ "$SHELL" == *"bash"* ]]; then
    if ! grep -q "export GITHUB_TOKEN=" ~/.bashrc 2>/dev/null; then
        echo "export GITHUB_TOKEN='$TOKEN'" >> ~/.bashrc
        echo -e "${GREEN}✓ Added to ~/.bashrc${NC}"
    else
        echo -e "${GREEN}✓ GITHUB_TOKEN already in ~/.bashrc${NC}"
    fi
elif [[ "$SHELL" == *"zsh"* ]]; then
    if ! grep -q "export GITHUB_TOKEN=" ~/.zshrc 2>/dev/null; then
        echo "export GITHUB_TOKEN='$TOKEN'" >> ~/.zshrc
        echo -e "${GREEN}✓ Added to ~/.zshrc${NC}"
    else
        echo -e "${GREEN}✓ GITHUB_TOKEN already in ~/.zshrc${NC}"
    fi
fi

echo -e "${GREEN}✓ GITHUB_TOKEN set in current session${NC}"
echo ""

# Step 3: Verify Git Repository
echo -e "${YELLOW}[Step 3/5] Verify Git Repository${NC}"

REPO_URL="https://github.com/$OWNER/$REPO.git"
REMOTE_URL=$(git config --get remote.origin.url 2>/dev/null || echo "")

if [ "$REMOTE_URL" == "$REPO_URL" ]; then
    echo -e "${GREEN}✓ Git remote already configured: $REMOTE_URL${NC}"
else
    if [ -n "$REMOTE_URL" ]; then
        echo "Updating remote URL..."
        git remote set-url origin "$REPO_URL"
    else
        echo "Adding git remote..."
        git remote add origin "$REPO_URL"
    fi
    echo -e "${GREEN}✓ Git remote configured: $REPO_URL${NC}"
fi

echo ""

# Step 4: Configure GitHub CLI
echo -e "${YELLOW}[Step 4/5] Configure GitHub CLI${NC}"

if command -v gh &> /dev/null; then
    if gh auth status &>/dev/null; then
        echo -e "${GREEN}✓ GitHub CLI authenticated${NC}"
    else
        echo "GitHub CLI needs authentication..."
        echo "$TOKEN" | gh auth login --with-token
        echo -e "${GREEN}✓ GitHub CLI authenticated with token${NC}"
    fi
else
    echo -e "${YELLOW}⚠ GitHub CLI not found. Install from: https://cli.github.com${NC}"
    echo -e "${YELLOW}  Continuing without gh CLI (git operations will still work)${NC}"
fi

echo ""

# Step 5: Test Connection
echo -e "${YELLOW}[Step 5/5] Test GitHub Connection${NC}"

if command -v gh &> /dev/null; then
    if USER_LOGIN=$(gh api user --jq '.login' 2>/dev/null); then
        echo -e "${GREEN}✓ GitHub API accessible${NC}"
        echo -e "${GREEN}✓ Authenticated as: $USER_LOGIN${NC}"
    else
        echo -e "${YELLOW}⚠ Could not verify GitHub connection (may retry during PR creation)${NC}"
    fi
fi

echo ""
echo -e "${CYAN}════════════════════════════════════════════════════════════════${NC}"
echo -e "${GREEN}✓ GitHub Authentication Setup Complete${NC}"
echo -e "${CYAN}════════════════════════════════════════════════════════════════${NC}"
echo ""
echo -e "${CYAN}Next Steps:${NC}"
echo -e "${YELLOW}  1. Verify token has these scopes: repo, workflow, admin:org_hook${NC}"
echo -e "${YELLOW}  2. Run: pull-request-agent to create a PR${NC}"
echo -e "${YELLOW}  3. Check .github/github-config.yml to verify repository settings${NC}"
echo ""
