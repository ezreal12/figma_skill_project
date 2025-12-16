# Installation Guide

This guide provides detailed instructions for installing and configuring the Figma MCP Integration Plugin for Claude Code.

## Overview

The installation process involves:
1. Setting up the Python environment
2. Installing the WebSocket server (Bun)
3. Configuring the Claude Code plugin
4. (Optional) Setting up the Figma plugin

Total estimated time: 15-30 minutes

---

## Prerequisites

Before you begin, ensure you have the following installed:

### Required

- **Python 3.9+** (Python 3.10+ recommended)
  - Check version: `python --version` or `python3 --version`
  - Download: https://www.python.org/downloads/

- **pip** (Python package manager)
  - Usually installed with Python
  - Check version: `pip --version` or `pip3 --version`

- **Bun** (JavaScript runtime for WebSocket server)
  - Version 1.0.0+
  - Download: https://bun.sh/
  - Check version: `bun --version`

- **Git** (for cloning the repository)
  - Check version: `git --version`

### Optional

- **Figma Account** (for testing with actual Figma files)
  - Free account available at https://www.figma.com/
  - Required only if you want to use the Figma plugin component

---

## OS-Specific Setup

### Windows

⚠️ **Windows users: WSL2 (Windows Subsystem for Linux) is recommended** for the best experience.

#### Option 1: WSL2 (Recommended)

1. Install WSL2:
```powershell
wsl --install
```

2. Install Ubuntu from Microsoft Store

3. Follow the Linux installation steps below

#### Option 2: Native Windows

1. Install Python from python.org

2. Install Bun:
```powershell
powershell -c "irm bun.sh/install.ps1 | iex"
```

3. Use PowerShell or Windows Terminal for all commands

4. Replace `python3` with `python` and `pip3` with `pip` in all commands

### macOS

#### Using Homebrew (Recommended)

1. Install Homebrew (if not already installed):
```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```

2. Install Python:
```bash
brew install python@3.11
```

3. Install Bun:
```bash
curl -fsSL https://bun.sh/install | bash
```

⚠️ **Note for M1/M2 Mac users**: Ensure you're using ARM-compatible versions. Bun and Python from Homebrew are natively compatible.

### Linux

#### Ubuntu/Debian

```bash
# Update package list
sudo apt update

# Install Python 3.10+
sudo apt install python3.10 python3-pip python3-venv

# Install Bun
curl -fsSL https://bun.sh/install | bash

# Install Git (if not already installed)
sudo apt install git
```

#### Fedora/RHEL/CentOS

```bash
# Install Python 3.10+
sudo dnf install python3.10 python3-pip

# Install Bun
curl -fsSL https://bun.sh/install | bash

# Install Git (if not already installed)
sudo dnf install git
```

---

## Step-by-Step Installation

### Step 1: Clone the Repository

```bash
# Clone the repository
git clone https://github.com/your-org/figma-mcp-integration-plugin.git

# Navigate to the project directory
cd figma-mcp-integration-plugin
```

📝 **Note**: Replace `your-org` with the actual repository organization/username.

### Step 2: Create Virtual Environment

Creating a virtual environment isolates the project dependencies from your system Python.

```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
# On Linux/macOS:
source venv/bin/activate

# On Windows (PowerShell):
.\venv\Scripts\Activate.ps1

# On Windows (CMD):
.\venv\Scripts\activate.bat
```

💡 **Tip**: Your terminal prompt should change to show `(venv)` when the virtual environment is active.

### Step 3: Install Python Dependencies

```bash
# Upgrade pip to the latest version
pip install --upgrade pip

# Install project dependencies
pip install -r requirements.txt
```

Expected packages to be installed:
- `websocket-client==1.6.4` - WebSocket communication
- `pytest==7.4.3` - Testing framework

### Step 4: Set Up WebSocket Server

The WebSocket server handles real-time communication between Claude Code and Figma.

```bash
# Install Bun dependencies (if package.json exists)
bun install

# Start the WebSocket server
bun socket
```

Expected output:
```
WebSocket server listening on ws://localhost:3055
```

⚠️ **Important**: Keep this terminal window open. The server must be running for the plugin to work.

💡 **Tip**: To run the server in the background:
```bash
# Linux/macOS:
nohup bun socket > websocket.log 2>&1 &

# Windows (PowerShell):
Start-Process bun -ArgumentList "socket" -WindowStyle Hidden
```

### Step 5: Verify Installation

Run the following commands to verify everything is installed correctly:

```bash
# Check Python version
python3 --version
# Expected: Python 3.9.0 or higher

# Check pip packages
pip list | grep websocket-client
# Expected: websocket-client 1.6.4

# Check pytest
pytest --version
# Expected: pytest 7.4.3

# Check Bun
bun --version
# Expected: 1.0.0 or higher

# Run unit tests
pytest scripts/tests/
```

Expected test output:
```
============================= test session starts ==============================
collected X items

scripts/tests/test_figma_client.py ........                              [100%]

============================== X passed in X.XXs ===============================
```

---

## Claude Code Integration

### Install the Plugin

#### Method 1: From Claude Code CLI

```bash
claude code install figma-mcp-integration
```

#### Method 2: Manual Installation

1. Copy the plugin directory to Claude Code's plugin folder:

```bash
# Find Claude Code's plugin directory
# Usually: ~/.claude-code/plugins/ or ~/Library/Application Support/Claude/plugins/

# Copy the plugin
cp -r figma-mcp-integration-plugin ~/.claude-code/plugins/figma-mcp-integration
```

### Configuration File

The plugin configuration is stored in `plugin.json`:

```json
{
  "name": "figma-mcp-integration",
  "version": "1.0.0",
  "description": "Claude Code 스킬로 Figma와 직접 통합 (MCP 서버 제거)",
  "author": "Your Team",
  "keywords": ["figma", "design", "automation", "websocket"],
  "skills": [
    "figma-document",
    "figma-text",
    "figma-layout",
    "figma-styling",
    "figma-components",
    "figma-annotations",
    "figma-elements",
    "figma-export"
  ],
  "dependencies": {
    "python": "3.9+",
    "websocket-client": "1.6.4"
  }
}
```

📝 **Note**: No manual configuration changes are typically needed.

### Verify Claude Code Integration

1. Start Claude Code:
```bash
claude code
```

2. List installed plugins:
```bash
claude code plugins list
```

Expected output should include:
```
figma-mcp-integration (v1.0.0)
  - 8 skills available
```

3. List available skills:
```bash
claude code skills list | grep figma
```

Expected output:
```
figma-document       - Read Figma document structure
figma-text           - Modify text content
figma-layout         - Manage layout and positioning
figma-styling        - Apply styles and colors
figma-components     - Work with components
figma-annotations    - Manage comments and annotations
figma-elements       - Create design elements
figma-export         - Export images and assets
```

---

## Figma Plugin Setup (Optional)

This section is only required if you want to test with actual Figma files.

### Step 1: Create manifest.json

The Figma plugin needs a manifest file:

```json
{
  "name": "Claude Code Integration",
  "id": "figma-claude-code",
  "api": "1.0.0",
  "main": "code.js",
  "ui": "ui.html",
  "editorType": ["figma"]
}
```

### Step 2: Configure WebSocket Connection

The plugin connects to `ws://localhost:3055` by default.

To change the WebSocket URL, edit the connection settings in your Figma plugin code:

```javascript
const ws = new WebSocket('ws://localhost:3055');
```

### Step 3: Test the Connection

1. Open Figma Desktop app

2. Go to Plugins → Development → Import plugin from manifest

3. Select your manifest.json file

4. Run the plugin from Plugins → Development → Claude Code Integration

5. Check the WebSocket server logs for connection confirmation

Expected log entry:
```
[INFO] Client connected from Figma
```

---

## Troubleshooting

### Issue 1: "Connection refused: localhost:3055"

**Cause**: WebSocket server is not running.

**Solution**:
```bash
# Start the WebSocket server
bun socket

# Verify it's running
curl http://localhost:3055
# Or check with:
lsof -i :3055  # Linux/macOS
netstat -ano | findstr :3055  # Windows
```

### Issue 2: "No module named 'websocket'"

**Cause**: Dependencies not installed or virtual environment not activated.

**Solution**:
```bash
# Activate virtual environment
source venv/bin/activate  # Linux/macOS
.\venv\Scripts\Activate.ps1  # Windows

# Install dependencies
pip install -r requirements.txt
```

### Issue 3: "Timeout: No response from Figma plugin"

**Cause**: Figma plugin is not running or not connected to WebSocket server.

**Solution**:
1. Ensure Figma plugin is running in Figma Desktop app
2. Check WebSocket server logs for connection status
3. Verify WebSocket URL in Figma plugin matches server address
4. Check firewall settings (port 3055 should be open)

### Issue 4: "Python version too old"

**Cause**: Python 3.8 or older is installed.

**Solution**:
```bash
# Check Python version
python3 --version

# Install Python 3.10+ (Ubuntu/Debian):
sudo apt install python3.10 python3.10-venv

# Create virtual environment with specific version
python3.10 -m venv venv
```

### Issue 5: "Permission denied" on Linux/macOS

**Cause**: Script files don't have execute permissions.

**Solution**:
```bash
# Add execute permissions
chmod +x scripts/*.py

# Or install with sudo (not recommended):
sudo pip install -r requirements.txt
```

### Checking Logs

Logs are crucial for debugging. Here's where to find them:

**WebSocket Server Logs**:
```bash
# If running in foreground, logs appear in terminal
# If running in background:
tail -f websocket.log  # Linux/macOS
type websocket.log     # Windows
```

**Python Logs**:
```bash
# Enable debug logging
export PYTHONPATH=./scripts
python3 -c "import logging; logging.basicConfig(level=logging.DEBUG)"
```

**Claude Code Logs**:
```bash
# View Claude Code logs
claude code logs

# Follow logs in real-time
claude code logs --follow
```

---

## Installation Verification

Run this comprehensive verification script:

```bash
#!/bin/bash

echo "=== Figma MCP Integration Plugin - Installation Verification ==="
echo ""

echo "1. Checking Python version..."
python3 --version || echo "❌ Python not found"
echo ""

echo "2. Checking virtual environment..."
if [[ "$VIRTUAL_ENV" != "" ]]; then
  echo "✅ Virtual environment active: $VIRTUAL_ENV"
else
  echo "⚠️  Virtual environment not activated"
fi
echo ""

echo "3. Checking Python dependencies..."
pip list | grep websocket-client || echo "❌ websocket-client not installed"
pip list | grep pytest || echo "❌ pytest not installed"
echo ""

echo "4. Checking Bun..."
bun --version || echo "❌ Bun not found"
echo ""

echo "5. Checking WebSocket server..."
if curl -s http://localhost:3055 > /dev/null 2>&1; then
  echo "✅ WebSocket server is running on port 3055"
else
  echo "⚠️  WebSocket server not running (this is OK if you haven't started it yet)"
fi
echo ""

echo "6. Running unit tests..."
pytest scripts/tests/ -v
echo ""

echo "=== Verification Complete ==="
```

Save this as `verify_installation.sh` and run:
```bash
chmod +x verify_installation.sh
./verify_installation.sh
```

### Expected Results

All checks should show ✅ or PASSED:
- Python 3.9+ detected
- Virtual environment active
- All dependencies installed
- Bun installed
- WebSocket server running (or noted as not started)
- All unit tests passing

---

## Next Steps

After successful installation:

1. **Read the Usage Guide**: See [README.md](./README.md) for detailed usage instructions

2. **Explore Example Code**: Check the `skills/` directory for 8 skill examples:
   - `skills/figma-document/SKILL.md` - Document operations
   - `skills/figma-text/SKILL.md` - Text manipulation
   - `skills/figma-layout/SKILL.md` - Layout management
   - `skills/figma-styling/SKILL.md` - Styling and colors
   - `skills/figma-components/SKILL.md` - Component workflows
   - `skills/figma-annotations/SKILL.md` - Comments and annotations
   - `skills/figma-elements/SKILL.md` - Element creation
   - `skills/figma-export/SKILL.md` - Export functionality

3. **Run Your First Command**: Try a simple test:
```bash
# Activate the figma-document skill in Claude Code
# Then run a command like:
# "Read the current Figma document structure"
```

4. **Review Architecture**: See [FINAL_REPORT.md](./FINAL_REPORT.md) for complete project documentation

5. **Join the Community**: Report issues and contribute at the project repository

---

## FAQ

### Q1: Do I need a Figma account to use this plugin?

**A**: No, the plugin can be used without a Figma account for testing and development. However, to use it with actual Figma files, you'll need:
- A Figma account (free tier is sufficient)
- The Figma Desktop app (for plugin development)
- Or Figma API access token (for API-based operations)

### Q2: Can I use this plugin with Figma in a web browser?

**A**: The WebSocket-based features require the Figma Desktop app with a custom plugin. However, you can use the Figma API-based features with just an API token, which works with both web and desktop versions.

### Q3: What's the difference between the 8 skills?

**A**: Each skill focuses on a specific domain:
- **figma-document**: Reading file structure, pages, frames
- **figma-text**: Text content, fonts, styling
- **figma-layout**: Positioning, alignment, constraints
- **figma-styling**: Colors, effects, fills, strokes
- **figma-components**: Components, instances, variants
- **figma-annotations**: Comments, reactions, threads
- **figma-elements**: Creating shapes, groups, layers
- **figma-export**: Exporting images, PDFs, assets

All skills have equal priority and can be used independently or together.

### Q4: How do I update the plugin to a newer version?

**A**:
```bash
# Pull latest changes
cd figma-mcp-integration-plugin
git pull origin main

# Update dependencies
source venv/bin/activate  # or .\venv\Scripts\Activate.ps1 on Windows
pip install --upgrade -r requirements.txt

# Restart WebSocket server
bun socket
```

### Q5: Can I use this plugin offline?

**A**: Yes, for local development and testing. The WebSocket server runs locally and doesn't require internet. However, actual Figma file operations require:
- Connection to Figma's servers (for cloud files)
- Or local Figma files (for offline work)

### Q6: What are the system requirements?

**A**:
- **OS**: Windows 10+, macOS 10.15+, or Linux (Ubuntu 20.04+, Fedora 35+)
- **RAM**: 4GB minimum, 8GB recommended
- **Disk Space**: 500MB for installation
- **Network**: Port 3055 available for WebSocket server

### Q7: How do I uninstall the plugin?

**A**:
```bash
# Deactivate virtual environment
deactivate

# Remove plugin directory
rm -rf figma-mcp-integration-plugin

# Remove from Claude Code
claude code uninstall figma-mcp-integration
```

### Q8: Can I contribute to this project?

**A**: Yes! Contributions are welcome. Please:
1. Fork the repository
2. Create a feature branch
3. Submit a pull request
4. Follow the coding standards in the project

### Q9: Is this plugin compatible with Figma FigJam?

**A**: Currently, the plugin is designed for Figma design files. FigJam support may be added in future versions.

### Q10: Where can I get help if I'm stuck?

**A**:
1. Check this installation guide
2. Review [README.md](./README.md) for usage help
3. Check [FINAL_REPORT.md](./FINAL_REPORT.md) for technical details
4. Search existing issues on the project repository
5. Open a new issue with detailed error logs and steps to reproduce

---

## Support

If you encounter issues not covered in this guide:

1. **Check the logs**: WebSocket server, Python, and Claude Code logs
2. **Search documentation**: README.md, FINAL_REPORT.md
3. **Report issues**: Include OS, Python version, error logs, and steps to reproduce

For general questions or discussions, join the community forum (link TBD).

---

**Installation Guide Version**: 1.0.0
**Last Updated**: 2025-12-16
**Maintained By**: Your Team
