
# Advanced AI Practical Learning (MIK)

## 02. Complete Setup for AI Development (34:36)

## Overview

This tutorial covers setting up a complete AI development environment for building AI assistants and agents locally. The instructor walks through installing VS Code, Python 3, and Ollama, then provides a deep dive into how Ollama works under the hood.

---

## Chapter 1-2: VS Code Setup

### Why VS Code?
- **Wide Extension Ecosystem**: Many available extensions
- **Free & Lightweight**: No cost, runs efficiently
- **Built-in Terminal**: Execute commands directly
- **Alternatives**: PyCharm, Cursor (personal preference)

### Installation Steps
```bash
# Download from https://code.visualstudio.com/
# Select your OS: Windows, Mac, or Linux
```

### Required Extension
```
1. Open VS Code
2. Click Extensions icon (left sidebar)
3. Search "Python"
4. Install the extension with ~230M+ downloads
```

---

## Chapter 3: Python Installation

### Why Python for AI/ML?
- **Standard Language**: Most AI/ML SDKs are Python-first
- Examples: OpenAI SDK, Ollama package, LangChain, PyTorch

### Installation Commands

**macOS/Linux:**
```bash
# Install Homebrew first (if not installed)
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# Install Python 3
brew install python3

# Verify installation
python3 --version
```

**Windows:**
```bash
# Use winget
winget install Python.Python.3.12

# Verify
python --version
```

---

## Chapter 4-5: Ollama Setup

### What is Ollama?
- **Free, open-source platform** for running LLMs locally
- Created by Jeffrey Morgan and Michael Chiang in 2023
- Downloads and runs LLMs on your local machine
- **100% offline capable** after model download
- No API costs, complete privacy

### Installation

**macOS/Linux:**
```bash
curl -fsSL https://ollama.com/install.sh | sh
```

**Windows:**
```bash
# Download from https://ollama.com/download
```

### Verify Installation
```bash
ollama --version
```

---

## Chapter 6: How Ollama Works

### Architecture Diagram

```
┌─────────────────────────────────────────────────────────────┐
│                     YOUR LOCAL MACHINE                       │
│                                                              │
│  ┌─────────────────────────────────────────────────────┐    │
│  │                  OLLAMA SERVER                       │    │
│  │            (Runs on localhost:11434)                 │    │
│  │                                                      │    │
│  │  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐  │    │
│  │  │   Model 1   │  │   Model 2   │  │   Model 3   │  │    │
│  │  │  (qwen3:4b) │  │  (llama3)   │  │  (mistral)  │  │    │
│  │  └─────────────┘  └─────────────┘  └─────────────┘  │    │
│  └─────────────────────────────────────────────────────┘    │
│                            │                                 │
│                            ▼                                 │
│  ┌─────────────────────────────────────────────────────┐    │
│  │         OpenAI-Compatible REST API                   │    │
│  │              http://localhost:11434                  │    │
│  └─────────────────────────────────────────────────────┘    │
│                            │                                 │
│         ┌──────────────────┼──────────────────┐             │
│         ▼                  ▼                  ▼             │
│    ┌─────────┐       ┌─────────┐       ┌─────────┐         │
│    │ Terminal│       │ Python  │       │ Your App│         │
│    │  curl   │       │ Script  │       │         │         │
│    └─────────┘       └─────────┘       └─────────┘         │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

### Port Number Memory Trick
**Port 11434** mimics "LLAMA":
- `1` → looks like `L`
- `1` → looks like `L`
- `4` → looks like `A`
- `3` → rotated looks like `M`
- `4` → looks like `A`

---

## Chapter 7: Running Models

### Start Ollama Server
```bash
ollama serve
```

### Download and Run a Model
```bash
# Format: ollama run <model-family>:<size>
ollama run qwen3:4b
```

### Model Naming Convention
```
qwen3:4b
  │     │
  │     └── Size: 4 billion parameters
  └── Family: Qwen 3 (by Alibaba)
```

### Interactive Chat
```bash
>>> Hello, how are you?
# Model responds with thinking process visible
# Then provides final answer
```

### Exit Chat
```bash
>>> /bye
```

---

## Chapter 8: Deep Dive - What Gets Downloaded

### Directory Structure

```
~/.ollama/
├── models/
│   ├── manifests/
│   │   └── registry.ollama.ai/
│   │       └── library/
│   │           └── qwen3/
│   │               └── 4b           # JSON config file
│   │
│   ├── blobs/
│   │   ├── sha256:abc123...         # Model weights (~2.5GB)
│   │   ├── sha256:def456...         # Config
│   │   ├── sha256:ghi789...         # Template
│   │   ├── sha256:jkl012...         # License
│   │   └── sha256:mno345...         # Parameters
│   │
│   └── metadata/
│
├── history
├── id_ed25519
└── id_ed25519.pub
```

### Manifest JSON Structure
```json
{
  "schemaVersion": 2,
  "mediaType": "application/vnd.docker.distribution.manifest.v2+json",
  "config": {
    "mediaType": "application/vnd.docker.container.image.v1+json",
    "digest": "sha256:config_hash_here",
    "size": 456
  },
  "layers": [
    {
      "mediaType": "application/vnd.ollama.image.model",
      "digest": "sha256:model_hash_here",
      "size": 2500000000
    },
    {
      "mediaType": "application/vnd.ollama.image.template",
      "digest": "sha256:template_hash_here",
      "size": 156
    },
    {
      "mediaType": "application/vnd.ollama.image.license",
      "digest": "sha256:license_hash_here",
      "size": 1234
    },
    {
      "mediaType": "application/vnd.ollama.image.params",
      "digest": "sha256:params_hash_here",
      "size": 567
    }
  ]
}
```

### Layer Breakdown

| Layer | File | Size | Purpose |
|-------|------|------|---------|
| 1 | Model weights | ~2.5 GB | Actual learned parameters |
| 2 | Config | ~4 KB | Model configuration |
| 3 | Template | ~156 bytes | Prompt formatting |
| 4 | License | Small | Legal information |
| 5 | Parameters | Small | Temperature, token limits |

---

## Chapter 9: Content-Addressable Storage (CAS)

### What is CAS?
Instead of storing files by name, files are stored by their **content hash** (SHA-256).

### Why SHA/Digest Names?

**Reason 1: Data Integrity Verification**
```
Original File → SHA-256 → "abc123..."
                        ↓
Downloaded File → SHA-256 → "abc123..." ✓ Match = No corruption
                        ↓
Tampered File → SHA-256 → "xyz789..." ✗ Mismatch = Corrupted!
```

**Reason 2: Deduplication (Space Saving)**

Without CAS:
```
models/
├── qwen3-4b/
│   └── config.json (same content)
└── qwen3-1.7b/
    └── config.json (same content)  ← Duplicate!
```

With CAS:
```
blobs/
└── sha256:abc123...  ← Single copy, used by both models!
```

### CAS Flow Diagram

```
┌─────────────────────────────────────────────────────────────┐
│                    DOWNLOAD PROCESS                          │
│                                                              │
│  ┌──────────────┐                                           │
│  │ Remote Model │                                           │
│  │   Registry   │                                           │
│  └──────┬───────┘                                           │
│         │                                                    │
│         ▼                                                    │
│  ┌──────────────┐     ┌──────────────┐                      │
│  │   Download   │────▶│  Calculate   │                      │
│  │    Layer     │     │   SHA-256    │                      │
│  └──────────────┘     └──────┬───────┘                      │
│                               │                              │
│                               ▼                              │
│                    ┌──────────────────┐                     │
│                    │ Compare with     │                     │
│                    │ Expected Hash    │                     │
│                    └────────┬─────────┘                     │
│                             │                                │
│              ┌──────────────┼──────────────┐               │
│              ▼              ▼              ▼               │
│         ┌────────┐    ┌────────┐    ┌────────┐            │
│         │ Match  │    │ Mismatch│    │ Exists │            │
│         │   ✓    │    │   ✗    │    │   ✓    │            │
│         └────────┘    └────────┘    └────────┘            │
│              │              │              │               │
│              ▼              ▼              ▼               │
│         Store in       Re-download    Skip (save         │
│         blobs/         (corrupted)    bandwidth!)         │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

### Companies Using CAS
- **Docker**: Container image layers
- **Git**: Object storage
- **Hugging Face**: Model versioning
- **Ollama**: LLM storage

---

## Python Code Examples

### Example 1: Basic Ollama API Call

```python
import requests
import json

def chat_with_ollama(prompt: str, model: str = "qwen3:4b") -> str:
    """
    Send a prompt to Ollama and get a response.
    
    Args:
        prompt: The message to send
        model: The model to use (default: qwen3:4b)
    
    Returns:
        The model's response text
    """
    url = "http://localhost:11434/api/generate"
    
    payload = {
        "model": model,
        "prompt": prompt,
        "stream": False  # Get complete response at once
    }
    
    response = requests.post(url, json=payload)
    response.raise_for_status()
    
    return response.json()["response"]


# Usage
if __name__ == "__main__":
    result = chat_with_ollama("What is Python?")
    print(result)
```

### Example 2: Streaming Response

```python
import requests
import json

def chat_stream(prompt: str, model: str = "qwen3:4b"):
    """
    Stream responses from Ollama for real-time output.
    """
    url = "http://localhost:11434/api/generate"
    
    payload = {
        "model": model,
        "prompt": prompt,
        "stream": True
    }
    
    with requests.post(url, json=payload, stream=True) as response:
        for line in response.iter_lines():
            if line:
                data = json.loads(line)
                if "response" in data:
                    print(data["response"], end="", flush=True)
                if data.get("done"):
                    print()  # New line at end


# Usage
chat_stream("Explain machine learning in simple terms")
```

### Example 3: Chat with Conversation History

```python
import requests
from typing import List, Dict

class OllamaChat:
    """Maintains conversation history with Ollama."""
    
    def __init__(self, model: str = "qwen3:4b"):
        self.model = model
        self.history: List[Dict[str, str]] = []
        self.url = "http://localhost:11434/api/chat"
    
    def send(self, message: str) -> str:
        """Send a message and get response."""
        self.history.append({
            "role": "user",
            "content": message
        })
        
        payload = {
            "model": self.model,
            "messages": self.history,
            "stream": False
        }
        
        response = requests.post(self.url, json=payload)
        response.raise_for_status()
        
        assistant_message = response.json()["message"]["content"]
        
        self.history.append({
            "role": "assistant",
            "content": assistant_message
        })
        
        return assistant_message
    
    def clear_history(self):
        """Reset conversation."""
        self.history = []


# Usage
chat = OllamaChat()

print("User: Hello!")
print(f"AI: {chat.send('Hello!')}")

print("\nUser: What did I just say?")
print(f"AI: {chat.send('What did I just say?')}")
```

### Example 4: List Available Models

```python
import requests

def list_models() -> list:
    """Get list of downloaded models."""
    response = requests.get("http://localhost:11434/api/tags")
    response.raise_for_status()
    
    models = response.json()["models"]
    
    for model in models:
        print(f"Name: {model['name']}")
        print(f"Size: {model['size'] / 1e9:.2f} GB")
        print(f"Modified: {model['modified_at']}")
        print("-" * 40)
    
    return models


# Usage
list_models()
```

### Example 5: Pull (Download) a Model

```python
import requests

def pull_model(model_name: str):
    """Download a model from Ollama registry."""
    url = "http://localhost:11434/api/pull"
    
    payload = {"name": model_name}
    
    with requests.post(url, json=payload, stream=True) as response:
        for line in response.iter_lines():
            if line:
                data = requests.json.loads(line)
                status = data.get("status", "")
                if "completed" in data and "total" in data:
                    progress = (data["completed"] / data["total"]) * 100
                    print(f"\r{status}: {progress:.1f}%", end="")
                else:
                    print(f"\r{status}", end="")


# Usage
pull_model("llama3:8b")
```

---

## Complete Setup Checklist

```
┌─────────────────────────────────────────────────────────────┐
│                    SETUP CHECKLIST                           │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  □ Install VS Code                                          │
│    └── https://code.visualstudio.com/                       │
│                                                              │
│  □ Install Python Extension in VS Code                      │
│    └── Search "Python" in Extensions                        │
│                                                              │
│  □ Install Python 3                                         │
│    └── brew install python3 (Mac/Linux)                     │
│    └── winget install Python.Python.3.12 (Windows)          │
│                                                              │
│  □ Verify Python Installation                               │
│    └── python3 --version                                    │
│                                                              │
│  □ Install Ollama                                           │
│    └── curl -fsSL https://ollama.com/install.sh | sh        │
│                                                              │
│  □ Verify Ollama Installation                               │
│    └── ollama --version                                     │
│                                                              │
│  □ Start Ollama Server                                      │
│    └── ollama serve                                         │
│                                                              │
│  □ Download a Model                                         │
│    └── ollama run qwen3:4b                                  │
│                                                              │
│  □ Test the Model                                           │
│    └── Type "Hello" and press Enter                         │
│                                                              │
│  □ Exit Chat                                                │
│    └── /bye                                                 │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

---

## Key Takeaways

1. **VS Code + Python Extension** = Development environment
2. **Python 3** = Primary language for AI/ML work
3. **Ollama** = Local LLM runner with OpenAI-compatible API
4. **Port 11434** = Ollama's default port (remember: LLAMA)
5. **Content-Addressable Storage** = Files stored by hash, not name
6. **SHA-256 Digests** = Data integrity verification
7. **Deduplication** = Same content = same hash = stored once

---

## Next Steps

In the next video, you'll:
- Create an AI Assistant project in VS Code
- Write Python code to interact with Ollama
- Build a basic AI assistant
- Learn about the OpenAI-compatible API

---

## Commands Quick Reference

```bash
# Ollama Commands
ollama serve                    # Start server
ollama run <model>              # Run a model
ollama list                     # List downloaded models
ollama pull <model>             # Download a model
ollama rm <model>               # Remove a model
ollama ps                       # Show running models

# Model Examples
ollama run qwen3:4b             # Qwen 3 with 4B parameters
ollama run qwen3:1.7b           # Smaller Qwen 3
ollama run llama3:8b            # Llama 3 with 8B parameters
ollama run mistral              # Mistral model

# Python
python3 --version               # Check Python version
pip install requests            # Install HTTP library
pip install ollama              # Install Ollama Python SDK
```

---

## 03. Build Your First AI Assistant in Python (34:40)

## Overview

This video builds the **most basic AI assistant** using Python, OpenAI's standard API format, and a locally-running LLM (qwen3:4b via Ollama). It covers virtual environments, the OpenAI-compatible API standard, and writing your first LLM interaction code.

---

## Chapter 1-2: Recap of Previous Videos

### Prerequisites Already Set Up

| Component | Purpose | Status |
|-----------|---------|--------|
| **VS Code** | IDE for coding | ✅ Installed |
| **Python 3** | Programming language | ✅ Installed |
| **Ollama** | Local LLM runner | ✅ Installed |
| **qwen3:4b** | The LLM model | ✅ Downloaded |

### Model Note for Low-Power Machines

```
If using i3 or low-spec laptop:
- Instead of qwen3:4b (4B params)
- Use qwen3:1.7b (1.7B params) or qwen3:0.25b (0.25B params)
```

---

## Chapter 3: Virtual Environment (Deep Dive)

### The Problem: Dependency Conflicts

**Scenario:** You have two projects needing different versions of the same package.

```
┌─────────────────────────────────────────────────────────────┐
│                    GLOBAL PYTHON FOLDER                      │
│                                                              │
│  Package: mlx                                                │
│  Version: 0.32.1  ← (installed for Project A)               │
│                                                              │
│  Now you install mlx 0.42.1 for Project B...                │
│                                                              │
│  Package: mlx                                                │
│  Version: 0.42.1  ← (OVERWRITES 0.32.1!)                    │
│                                                              │
└─────────────────────────────────────────────────────────────┘

Project A needs 0.32.1 → BREAKS! (functionality changed/removed)
Project B needs 0.42.1 → Works fine
```

### The Solution: Virtual Environments

Each project gets its own isolated "box" (virtual environment) with its own packages.

```
┌──────────────────────────────────────────────────────────────┐
│                     GLOBAL PYTHON                             │
│                                                               │
│   ┌─────────────────┐  ┌─────────────────┐  ┌────────────┐ │
│   │  PROJECT A BOX  │  │  PROJECT B BOX  │  │ PROJECT C  │ │
│   │                 │  │                 │  │    BOX     │ │
│   │  mlx 0.32.1     │  │  mlx 0.42.1     │  │            │ │
│   │  xyz 1.0        │  │  xyz 2.0        │  │  ...       │ │
│   │  abc 3.0        │  │  abc 4.0        │  │            │ │
│   └─────────────────┘  └─────────────────┘  └────────────┘ │
│                                                               │
│   No conflicts! Each project is isolated.                    │
└──────────────────────────────────────────────────────────────┘
```

### Commands to Create & Activate

```bash
# Step 1: Navigate to project folder
cd simple_ai_assistant

# Step 2: Create virtual environment
python3 -m venv .venv
#   │        │  │
#   │        │  └── Name of the environment (industry standard: .venv)
#   │        └── venv module (built-in Python module)
#   └── Use Python 3

# Step 3: Activate (macOS/Linux)
source .venv/bin/activate

# Step 3: Activate (Windows - PowerShell)
.\.venv\Scripts\Activate.ps1
```

### What Happens After Activation

```bash
# Before activation:
user@machine simple_ai_assistant % 

# After activation (notice the (.venv) prefix):
(.venv) user@machine simple_ai_assistant %
```

### Verify Python Inside venv

```bash
which python3
# Output: /path/to/simple_ai_assistant/.venv/bin/python3
#         └── Points INSIDE the venv box, not global!
```

### VS Code Interpreter Selection

```
1. Press Cmd+Shift+P (Mac) / Ctrl+Shift+P (Windows)
2. Type: "Python: Select Interpreter"
3. Choose: ./.venv/bin/python3  ← the venv version
```

**Why this matters:** VS Code needs to know which Python to use for running your code and providing IntelliSense.

---

## Chapter 4: Python File Naming Standards

| Rule | Bad Example | Good Example |
|------|-------------|--------------|
| Use lowercase | `SimpleAI.py` | `simple_ai.py` |
| Use underscores (not spaces) | `simple ai assistant.py` | `simple_ai_assistant.py` |
| Use .py extension | `simple_ai.txt` | `simple_ai.py` |

```python
# File: simple_ai_assistant.py
```

---

## Chapter 5: OpenAI Standard API

### What is the OpenAI Standard API?

OpenAI created a **de facto industry standard** for how to interact with LLMs:

```
┌─────────────────────────────────────────────────────────────┐
│                  OPENAI API STANDARD                          │
│                                                              │
│   Request Format (JSON):                                     │
│   POST /v1/chat/completions                                  │
│   {                                                          │
│     "model": "gpt-4",                                        │
│     "messages": [                                            │
│       {"role": "system", "content": "You are helpful"},      │
│       {"role": "user", "content": "Hello!"}                  │
│     ]                                                        │
│   }                                                          │
│                                                              │
│   Response Format (JSON):                                    │
│   {                                                          │
│     "id": "...",                                             │
│     "choices": [{                                            │
│       "index": 0,                                            │
│       "message": {                                           │
│         "role": "assistant",                                 │
│         "content": "Hi there!"                               │
│       }                                                      │
│     }]                                                       │
│   }                                                          │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

### Who Adopts This Standard?

```
┌─────────────────────────────────────────────────────────────┐
│           COMPANIES USING OPENAI-COMPATIBLE API             │
│                                                              │
│  ✅ OpenAI (original)                                        │
│  ✅ Ollama (local LLMs)                                      │
│  ✅ Groq (fast inference)                                    │
│  ✅ Many others...                                           │
│                                                              │
│  Benefit: Write code once → works with any provider         │
└─────────────────────────────────────────────────────────────┘
```

### API Message Roles

| Role | Purpose | Example |
|------|---------|---------|
| `system` | Sets AI behavior/persona | "You are a helpful assistant" |
| `user` | The human's message | "What is Python?" |
| `assistant` | AI's previous responses | "Python is a language..." |

---

## Chapter 6-7: Writing the Code

### Install the OpenAI Package

```bash
# Inside activated virtual environment
pip install openai
```

**What this does:** Installs OpenAI's Python SDK **inside the venv** (not globally).

**Verification:**
```
.venv/
└── lib/
    └── python3.14/
        └── site-packages/
            └── openai/        ← Package installed here
                └── _client.py  ← Contains the OpenAI class
```

### Complete Code: simple_ai_assistant.py

```python
# ============================================================
# File: simple_ai_assistant.py
# Purpose: First basic AI assistant using Ollama + OpenAI SDK
# ============================================================

from openai import OpenAI

# ------------------------------------------------------------
# Step 1: Create the client
# ------------------------------------------------------------
# We point the base_url to Ollama's local server (port 11434)
# instead of OpenAI's cloud servers.
# The api_key is a dummy because Ollama doesn't require auth,
# but the OpenAI SDK requires the field to be present.
# ------------------------------------------------------------
client = OpenAI(
    base_url="http://127.0.0.1:11434/v1",  # Ollama's OpenAI-compatible endpoint
    api_key="dummy-key"                     # Required by SDK, ignored by Ollama
)

# ------------------------------------------------------------
# Step 2: Send a chat request
# ------------------------------------------------------------
# messages is a list — we can add more messages for multi-turn
# conversation later.
# ------------------------------------------------------------
response = client.chat.completions.create(
    model="qwen3:4b",                       # Our downloaded model
    messages=[
        {
            "role": "user",
            "content": "Hello LLM"
        }
    ]
)

# ------------------------------------------------------------
# Step 3: Print the full response object
# ------------------------------------------------------------
print("LLM RESPONSE:")
print(response)

# ------------------------------------------------------------
# Step 4: Extract just the content string
# ------------------------------------------------------------
# The response object structure:
# response.choices[0].message.content
#    │         │       │       └── The actual text
#    │         │       └── The message object
#    │         └── First choice in the list
#    └── ChatCompletion object
# ------------------------------------------------------------
print("\nEXTRACTED CONTENT:")
print(response.choices[0].message.content)
```

### Response Object Structure (Diagram)

```
ChatCompletion Object
│
├── id: "chatcmpl-123"
├── object: "chat.completion"
├── created: 1234567890
├── model: "qwen3:4b"
│
└── choices: [                    ← LIST
    │
    └── [0] Choice Object         ← FIRST INDEX
        │
        ├── index: 0
        ├── finish_reason: "stop"
        │
        └── message: Message Object
            │
            ├── role: "assistant"
            └── content: "Hello! I am Qwen..."   ← WHAT WE WANT
```

**Extraction path in Python:**
```python
response.choices[0].message.content
#        │       │       │       └── the text string
#        │       │       └── Message object
#        │       └── First choice
#        └── The ChatCompletion object
```

---

## Chapter 8: Running Ollama Server

### Before Running Python Code

The Ollama server **must be running** before your Python script can hit the API.

```bash
# Start Ollama server (runs in background on port 11434)
ollama serve
```

### Verify Server is Running

```bash
# Option 1: Browser
# Open: http://localhost:11434
# Should show: "Ollama is running"

# Option 2: Curl
curl http://localhost:11434
# Output: Ollama is running

# Option 3: Check downloaded models
ollama list
# Output:
# NAME          ID          SIZE    MODIFIED
# qwen3:4b      abc123...   2.5 GB  2 hours ago
```

### Architecture Flow

```
┌──────────────────────────────────────────────────────────────┐
│                                                               │
│   ┌─────────────────┐         HTTP Request                   │
│   │                 │  ────────────────────────────────►     │
│   │  Python Script  │        POST /v1/chat/completions       │
│   │                 │        http://127.0.0.1:11434          │
│   └─────────────────┘                                        │
│           │                                                   │
│           │                  ┌─────────────────────────┐     │
│           │                  │   OLLAMA SERVER          │     │
│           │                  │   localhost:11434        │     │
│           │                  │                         │     │
│           │                  │   ┌─────────────────┐   │     │
│           │                  │   │  qwen3:4b       │   │     │
│           │                  │   │  (4B params)    │   │     │
│           │                  │   └─────────────────┘   │     │
│           │                  │                         │     │
│           │                  │   Generates response    │     │
│           │                  └────────────┬────────────┘     │
│           │                               │                   │
│           │        HTTP Response          │                   │
│           │  ◄────────────────────────────┘                   │
│           ▼                                                    │
│   ┌─────────────────┐                                        │
│   │  ChatCompletion │                                        │
│   │  Object         │                                        │
│   └─────────────────┘                                        │
│                                                               │
└──────────────────────────────────────────────────────────────┘
```

---

## Chapter 9-10: Running the Code

### Execute

```bash
python3 simple_ai_assistant.py
```

### First Output (Full Response Object)

```
LLM RESPONSE:
ChatCompletion(
    id='chatcmpl-456',
    choices=[
        Choice(
            finish_reason='stop',
            index=0,
            message=Message(
                content="Hello! I am Qwen, a large language model developed by Tongyi Lab...",
                role='assistant'
            )
        )
    ],
    created=1234567890,
    model='qwen3:4b',
    object='chat.completion'
)
```

### Second Output (Extracted Content)

```
EXTRACTED CONTENT:
Hello! I am Qwen, a large language model developed by Tongyi Lab...
```

**Note:** Ollama returns JSON, but the OpenAI Python SDK parses it into a Python object (ChatCompletion).

---

## Key Concepts Summary

### 1. Virtual Environment Purpose

| Without venv | With venv |
|--------------|-----------|
| Global packages shared | Isolated per project |
| Version conflicts | No conflicts |
| System Python polluted | System Python clean |
| Hard to reproduce | Easy to reproduce |

### 2. OpenAI SDK with Ollama

```python
# The magic: just change base_url
client = OpenAI(
    base_url="http://127.0.0.1:11434/v1",  # ← points to Ollama
    api_key="dummy"                         # ← placeholder
)
```

### 3. Response Extraction Pattern

```python
# Memorable extraction:
text = response.choices[0].message.content
# "chooses the first choice's message content"
```

---

## Complete Setup Checklist

```
┌──────────────────────────────────────────────────────────────┐
│                  PROJECT SETUP CHECKLIST                      │
├──────────────────────────────────────────────────────────────┤
│                                                               │
│  □ Create project folder                                     │
│    └── mkdir simple_ai_assistant && cd simple_ai_assistant  │
│                                                               │
│  □ Create virtual environment                                │
│    └── python3 -m venv .venv                                │
│                                                               │
│  □ Activate venv                                             │
│    └── source .venv/bin/activate                            │
│                                                               │
│  □ Open VS Code                                              │
│    └── code .                                               │
│                                                               │
│  □ Select interpreter in VS Code                             │
│    └── Cmd+Shift+P → "Python: Select Interpreter"           │
│    └── Choose ./.venv/bin/python3                           │
│                                                               │
│  □ Install openai package                                    │
│    └── pip install openai                                   │
│                                                               │
│  □ Create Python file                                        │
│    └── touch simple_ai_assistant.py                         │
│                                                               │
│  □ Write code (see above)                                    │
│                                                               │
│  □ Start Ollama server (separate terminal)                   │
│    └── ollama serve                                         │
│                                                               │
│  □ Run your code                                             │
│    └── python3 simple_ai_assistant.py                       │
│                                                               │
└──────────────────────────────────────────────────────────────┘
```

---

## Common Errors & Fixes

| Error | Cause | Fix |
|-------|-------|-----|
| `ModuleNotFoundError: openai` | venv not activated | Run `source .venv/bin/activate` |
| `ConnectionError` | Ollama server not running | Run `ollama serve` |
| `model not found` | Model not downloaded | Run `ollama pull qwen3:4b` |
| Wrong Python version | Interpreter not selected | Select venv interpreter in VS Code |
| `pip` installs globally | venv not activated | Activate venv first |

---

## What's Next (Video 4 Preview)

The next video will improve this basic assistant by adding:

1. **While loop** — continuous conversation (multi-turn)
2. **Message history** — remember previous messages
3. **Tools/Function calling** — teach the LLM to use external tools
4. **System prompts** — control AI behavior/persona

### Preview: Multi-turn Conversation Loop

```python
# Coming in next video (conceptual preview):
messages = []  # Conversation history grows here

while True:
    user_input = input("You: ")
    if user_input == "exit":
        break
    
    messages.append({"role": "user", "content": user_input})
    
    response = client.chat.completions.create(
        model="qwen3:4b",
        messages=messages  # Full history sent each time
    )
    
    assistant_reply = response.choices[0].message.content
    messages.append({"role": "assistant", "content": assistant_reply})
    
    print(f"AI: {assistant_reply}")
```

---

## Key Takeaways

1. **Virtual environments are essential** — isolate project dependencies
2. **OpenAI API is the industry standard** — Ollama, Groq, and others adopt it
3. **Just change `base_url`** to switch between providers
4. **Response extraction**: `response.choices[0].message.content`
5. **Ollama must be running** before your Python script can interact with the LLM
6. **One request = one response** — this is the foundation; next video adds conversation memory

---

## 04. Make Your AI Assistant Chat Continuously (26:46)

## Overview

This video improves the basic AI assistant from Video 3 by:
1. **Eliminating hardcoded values** using `.env` files
2. **Adding a chat loop** for continuous conversation (like ChatGPT)
3. **Understanding the `role` field** in messages (user, assistant, system)

---

## Chapter 2: Recap of Video 3

### What We Built Previously

```python
from openai import OpenAI

client = OpenAI(
    base_url="http://127.0.0.1:11434/v1",  # ❌ Hardcoded
    api_key="dummy-key"                     # ❌ Hardcoded
)

response = client.chat.completions.create(
    model="qwen3:4b",                       # ❌ Hardcoded
    messages=[
        {"role": "user", "content": "Hello LLM"}
    ]
)

print(response.choices[0].message.content)
```

---

## Chapter 3: Problems in the Existing Code

### Problem 1: Hardcoded Values

```
┌─────────────────────────────────────────────────────────────┐
│                  HARDCODING PROBLEMS                         │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  ❌ base_url  = "http://127.0.0.1:11434/v1"  (hardcoded)    │
│  ❌ api_key   = "dummy-key"                  (hardcoded)    │
│  ❌ model     = "qwen3:4b"                   (hardcoded)    │
│                                                              │
│  Problems:                                                   │
│  ├── Changing values requires editing source code           │
│  ├── Multiple files = multiple edits needed                 │
│  ├── Secrets (API keys) visible in code                     │
│  └── No separation between config and logic                 │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

**Multi-file nightmare scenario:**

```
project/
├── assistant.py      ← base_url hardcoded here
├── agent.py          ← base_url hardcoded here too
├── tools.py          ← base_url hardcoded here too
└── utils.py          ← base_url hardcoded here too

If URL changes → edit ALL 4 files! ❌
```

### Problem 2: Assistant Talks Only Once

```
┌─────────────────────────────────────────────────────────────┐
│              SINGLE-INTERACTION FLOW (BAD)                   │
│                                                              │
│   User: "Hello LLM"                                          │
│         │                                                    │
│         ▼                                                    │
│   ┌─────────────┐                                            │
│   │  Python     │  → Send message                            │
│   │  Script     │  → Get response                            │
│   └─────────────┘  → Print response                          │
│         │          → EXIT! ❌                                │
│         ▼                                                    │
│   Conversation ends. No follow-up possible.                  │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

**This doesn't feel like an AI assistant** — real assistants allow back-and-forth conversation (like ChatGPT).

---

## Chapter 4: The `.env` File Solution

### What is a `.env` File?

A plain text file storing **environment variables** as key-value pairs.

```
# File: .env
BASE_URL=http://127.0.0.1:11434/v1
API_KEY=dummy-key
MODEL=qwen3:4b
```

### Syntax Rules

```
┌─────────────────────────────────────────────────────────────┐
│                    .env SYNTAX RULES                         │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  KEY=VALUE          ✅ Correct                               │
│  KEY = VALUE        ❌ Spaces around = not allowed           │
│  KEY="VALUE"        ✅ Quotes allowed (for values w/ spaces) │
│  # comment          ✅ Comments start with #                 │
│                                                              │
│  Naming convention: UPPER_SNAKE_CASE                         │
│  Examples: BASE_URL, API_KEY, MODEL_NAME                     │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

### Why `.env`?

| Benefit | Explanation |
|---------|-------------|
| **Centralized config** | All config in one place |
| **No source code edits** | Change values without touching `.py` files |
| **Secret safety** | `.env` is gitignored — never committed |
| **Clean code** | No hardcoded strings cluttering logic |
| **Environment separation** | Different `.env` for dev/staging/prod |
| **Industry standard** | Everyone uses `.env` |

### Why the Name `.env`?

```
.  →  Hidden file (invisible in normal file listing)
env →  Environment (holds environment variables)
```

**Critical:** Add `.env` to `.gitignore` so secrets don't leak to GitHub!

```gitignore
# File: .gitignore
.env
.venv/
__pycache__/
```

### Architecture: Configuration Flow

```
┌─────────────────────────────────────────────────────────────┐
│                    CONFIGURATION FLOW                        │
│                                                              │
│   ┌───────────────┐                                          │
│   │   .env file   │  ← Single source of truth                │
│   │               │                                          │
│   │  BASE_URL=... │                                          │
│   │  API_KEY=...  │                                          │
│   │  MODEL=...    │                                          │
│   └───────┬───────┘                                          │
│           │                                                  │
│           │ load_dotenv() reads this file                    │
│           ▼                                                  │
│   ┌───────────────────┐                                      │
│   │  OS Environment   │  ← Variables loaded into memory      │
│   │  Variables        │                                      │
│   └───────┬───────────┘                                      │
│           │                                                  │
│           │ os.getenv("KEY") fetches them                    │
│           ▼                                                  │
│   ┌───────────────┐                                          │
│   │ assistant.py  │  ← Code uses env vars, not literals     │
│   └───────────────┘                                          │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

---

## Chapter 5: Implementation with `.env`

### Step 1: Install the Package

```bash
# Activate venv first!
source .venv/bin/activate

# Install python-dotenv (note: package name has "python-" prefix)
pip install python-dotenv
```

**Note:** The package is installed as `python-dotenv` but imported as `dotenv`.

### Step 2: Create the `.env` File

```bash
# File: .env (project root, same level as assistant.py)
BASE_URL=http://127.0.0.1:11434/v1
API_KEY=dummy-key
MODEL=qwen3:4b
```

### Step 3: Update the Python Code

```python
# ============================================================
# File: assistant.py
# ============================================================

import os
from openai import OpenAI
from dotenv import load_dotenv

# ------------------------------------------------------------
# Load .env file into environment variables
# ------------------------------------------------------------
# By default, searches for ".env" in current directory
# and adds each KEY=VALUE as an environment variable.
# ------------------------------------------------------------
load_dotenv()

# ------------------------------------------------------------
# Fetch values from environment
# ------------------------------------------------------------
client = OpenAI(
    base_url=os.getenv("BASE_URL"),    # Read from .env
    api_key=os.getenv("API_KEY")       # Read from .env
)

response = client.chat.completions.create(
    model=os.getenv("MODEL"),          # Read from .env
    messages=[
        {"role": "user", "content": "Hello LLM"}
    ]
)

print(response.choices[0].message.content)
```

### Behind the Scenes: What `load_dotenv()` Does

```python
# Simplified internal logic (conceptual):
def load_dotenv(dotenv_path=".env"):
    # 1. Find the file
    if not os.path.exists(dotenv_path):
        return False
    
    # 2. Read line by line
    with open(dotenv_path) as f:
        for line in f:
            # 3. Parse KEY=VALUE
            key, value = line.strip().split("=", 1)
            
            # 4. Store as environment variable
            os.environ[key] = value
    
    return True
```

### Custom File Path (Optional)

```python
# If your file is named differently:
load_dotenv(".config")           # Use custom filename
load_dotenv("config/.env.dev")   # Use custom path
```

### Test Result

```bash
(.venv) $ python3 assistant.py
Hello! I am your friendly AI assistant. How can I help you today?
```

---

## Chapter 6: Understanding the `role` Field

### Why Does `role` Exist?

A chat involves **multiple speakers**. The LLM needs to know **who said what**.

```
┌─────────────────────────────────────────────────────────────┐
│                    THE ROLE CONCEPT                          │
│                                                              │
│  In a conversation, there are multiple speakers:            │
│                                                              │
│    ┌──────────┐                                             │
│    │   User   │  → "What is Python?"                        │
│    └────┬─────┘                                             │
│         │                                                    │
│         ▼                                                    │
│    ┌──────────┐                                             │
│    │Assistant │  → "Python is a programming language..."    │
│    └────┬─────┘                                             │
│         │                                                    │
│         ▼                                                    │
│    ┌──────────┐                                             │
│    │   User   │  → "Give me an example"                     │
│    └──────────┘                                             │
│                                                              │
│  The `role` field identifies WHO is speaking.                │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

### The Three Roles

| Role | Meaning | Who Sets It |
|------|---------|-------------|
| `user` | The human using the assistant | You (in requests) |
| `assistant` | The LLM's own response | The LLM (in responses) |
| `system` | Hidden instructions for AI behavior | You (optional, in requests) |

### Role Flow Diagram

```
┌─────────────────────────────────────────────────────────────┐
│                     MESSAGE FLOW                             │
│                                                              │
│   ┌──────────────────────────────────────────────────────┐  │
│   │                REQUEST (from you)                     │  │
│   │                                                       │  │
│   │  {                                                    │  │
│   │    "role": "user",          ← YOU are the speaker     │  │
│   │    "content": "Hello LLM"                             │  │
│   │  }                                                    │  │
│   └──────────────────────────┬───────────────────────────┘  │
│                              │                               │
│                              ▼                               │
│                       ┌────────────┐                         │
│                       │  LLM Model │                         │
│                       │ (qwen3:4b) │                         │
│                       └──────┬─────┘                         │
│                              │                               │
│                              ▼                               │
│   ┌──────────────────────────────────────────────────────┐  │
│   │                RESPONSE (from LLM)                    │  │
│   │                                                       │  │
│   │  {                                                    │  │
│   │    "role": "assistant",     ← LLM is the speaker      │  │
│   │    "content": "Hello! I am Qwen..."                   │  │
│   │  }                                                    │  │
│   └──────────────────────────────────────────────────────┘  │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

### The `system` Role

The `system` role sets **hidden instructions** that shape the AI's personality/behavior.

```python
messages=[
    {
        "role": "system",
        "content": "You are a helpful Python teacher. Explain everything simply."
    },
    {
        "role": "user",
        "content": "What is a loop?"
    }
]
```

**Think of it as:** "Act like my teacher and then teach me Python."

**Coming in future videos:** Deep dive into system prompts (persona control, constraints, formatting rules).

### Seeing the Role in Responses

```python
response = client.chat.completions.create(...)

# Check what role the LLM sent back
print(response.choices[0].message.role)
# Output: "assistant"  ← Always "assistant" for LLM responses
```

---

## Chapter 7: Building the Chat Loop

### Step-by-Step Evolution

#### Step 1: Naive Loop (Bad)

```python
# ❌ BAD: Infinite loop with hardcoded message
while True:
    response = client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=[
            {"role": "user", "content": "Hello"}  # Same every time!
        ]
    )
    print(response.choices[0].message.content)
```

**Why bad:** Sends the same "Hello" forever — not a real conversation.

#### Step 2: User Input Loop (Better)

```python
# ✅ Better: Get user input each iteration
while True:
    user_input = input("You: ")
    
    response = client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=[
            {"role": "user", "content": user_input}
        ]
    )
    
    print(f"Assistant: {response.choices[0].message.content}")
```

**Now it's interactive!** Each iteration accepts new user input.

#### Step 3: Add Exit Condition (Best)

```python
# ✅ Best: Loop with exit keyword
while True:
    user_input = input("You: ")
    
    # Check for exit keywords (case-insensitive)
    if user_input.lower() in ["exit", "quit", "bye", "goodbye"]:
        print("Goodbye!")
        break
    
    response = client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=[
            {"role": "user", "content": user_input}
        ]
    )
    
    print(f"Assistant: {response.choices[0].message.content}")
```

**Why `.lower()`?** So "Exit", "EXIT", "exit" all work.

---

## Chapter 8: Complete Final Code

```python
# ============================================================
# File: assistant.py
# Purpose: Conversational AI assistant with chat loop
# ============================================================

import os
from openai import OpenAI
from dotenv import load_dotenv

# ------------------------------------------------------------
# Load environment variables from .env
# ------------------------------------------------------------
load_dotenv()

# ------------------------------------------------------------
# Create OpenAI client pointing to local Ollama
# ------------------------------------------------------------
client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

# ------------------------------------------------------------
# Infinite conversation loop
# ------------------------------------------------------------
while True:
    # Get user input
    user_input = input("You: ")
    
    # Check for exit keywords (case-insensitive)
    if user_input.lower() in ["exit", "quit", "bye", "goodbye"]:
        print("Goodbye!")
        break
    
    # Send message to LLM
    response = client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=[
            {"role": "user", "content": user_input}
        ]
    )
    
    # Extract and print assistant's response
    print(f"Assistant: {response.choices[0].message.content}")
```

### Supporting Files

**`.env`**
```bash
BASE_URL=http://127.0.0.1:11434/v1
API_KEY=dummy-key
MODEL=qwen3:4b
```

**`.gitignore`**
```bash
.env
.venv/
__pycache__/
```

### Project Structure

```
simple_ai_assistant/
├── .venv/                    # Virtual environment (gitignored)
├── .env                      # Config values (gitignored)
├── .gitignore                # Git ignore rules
└── assistant.py              # Main code
```

---

## Chapter 8 (Demo): Running the Assistant

### Sample Conversation

```
(.venv) $ python3 assistant.py

You: Hi, how are you?
Assistant: Hello! I'm doing well, thank you for asking. I'm here to help you 
with any questions or tasks you might have. How can I assist you today?

You: How are you doing?
Assistant: I don't have feelings, but I'm functioning well and ready to help. 
How can I assist you today?

You: exit
Goodbye!

(.venv) $
```

### Verifying Role in Response

```python
# Adding role print to confirm:
print(response.choices[0].message.role)
# Output: "assistant"  ← Confirms LLM identifies itself as assistant
```

---

## Chapter 9: Deep Dive into `load_dotenv()`

### Inspecting the Method

```
Cmd + Click (Mac) / Ctrl + Click (Windows) on load_dotenv()
    ↓
Opens: dotenv/main.py
    ↓
Finds: def load_dotenv(dotenv_path=None, ...):
    ↓
Docstring: "Parses a .env file and loads all variables 
            found as environment variables."
```

### Method Signature (Simplified)

```python
def load_dotenv(dotenv_path: str = ".env", override: bool = False):
    """
    Parse a .env file and load all variables as environment variables.
    
    Args:
        dotenv_path: Path to the .env file (default: ".env")
        override:   Whether to override existing env vars (default: False)
    
    Returns:
        True if file was found and loaded, False otherwise
    """
    # ... implementation ...
```

### Key Parameter: `dotenv_path`

```python
# Default behavior — looks for ".env" in current directory
load_dotenv()

# Custom file name
load_dotenv(".config")

# Custom path
load_dotenv("config/.env.dev")

# Override existing environment variables
load_dotenv(override=True)
```

---

## Chapter 10: Complete Architecture Diagram

```
┌───────────────────────────────────────────────────────────────────┐
│                      FULL SYSTEM ARCHITECTURE                      │
│                                                                    │
│   ┌────────────────────────────────────────────────────────────┐  │
│   │                    PROJECT DIRECTORY                       │  │
│   │                                                             │  │
│   │  ┌─────────┐    load_dotenv()   ┌──────────────────┐      │  │
│   │  │ .env    │ ──────────────────►│ Environment Vars │      │  │
│   │  │         │                     │ (in memory)      │      │  │
│   │  │ BASE_   │                     │                  │      │  │
│   │  │  URL=.. │                     │ BASE_URL=...     │      │  │
│   │  │ API_KEY=│                     │ API_KEY=...      │      │  │
│   │  │ MODEL=..│                     │ MODEL=...        │      │  │
│   │  └─────────┘                     └────────┬─────────┘      │  │
│   │                                            │                │  │
│   │                                  os.getenv("KEY")           │  │
│   │                                            │                │  │
│   │                                            ▼                │  │
│   │  ┌─────────────────────────────────────────────────────┐   │  │
│   │  │              assistant.py                            │   │  │
│   │  │                                                      │   │  │
│   │  │  while True:                                         │   │  │
│   │  │      user_input = input("You: ")                     │   │  │
│   │  │      if user_input.lower() in ["exit",...]: break    │   │  │
│   │  │      response = client.chat.completions.create(...)  │   │  │
│   │  │      print(f"Assistant: {response...content}")       │   │  │
│   │  └──────────────────────┬───────────────────────────────┘   │  │
│   │                          │                                   │  │
│   └──────────────────────────┼───────────────────────────────────┘  │
│                              │                                       │
│                              │ HTTP POST                             │
│                              ▼                                       │
│   ┌────────────────────────────────────────────────────────────┐  │
│   │              OLLAMA SERVER (localhost:11434)               │  │
│   │                                                             │  │
│   │                  ┌──────────────────┐                      │  │
│   │                  │   qwen3:4b       │                      │  │
│   │                  │   (4B params)    │                      │  │
│   │                  └──────────────────┘                      │  │
│   │                                                             │  │
│   └────────────────────────────────────────────────────────────┘  │
│                                                                    │
└───────────────────────────────────────────────────────────────────┘
```

---

## Key Takeaways

### 1. Environment Variables Best Practice

```
❌ Bad:  base_url = "http://127.0.0.1:11434/v1"
✅ Good: base_url = os.getenv("BASE_URL")
```

### 2. The Three Roles

| Role | Speaker | When Used |
|------|---------|-----------|
| `user` | Human | In your requests |
| `assistant` | LLM | In LLM responses |
| `system` | Instructions | Optional, controls AI behavior |

### 3. Chat Loop Pattern

```python
while True:
    user_input = input("You: ")
    if user_input.lower() in ["exit", "quit", "bye"]:
        break
    # ... send to LLM, print response ...
```

### 4. Security Reminder

**Always add `.env` to `.gitignore`!** API keys are secrets.

---

## Chapter 10: What's Next

The next video will improve the assistant further:

1. **Conversation history** — currently each message is independent; the LLM doesn't remember previous messages
2. **Multi-turn context** — sending the full `messages` list so the LLM remembers the conversation
3. **System prompts** — deeper dive into controlling AI behavior
4. **Tools/Function calling** — letting the LLM call external functions

### Preview: Conversation Memory (Next Video)

```python
# Coming next: accumulate conversation history
messages = []  # Grows over time

while True:
    user_input = input("You: ")
    if user_input.lower() == "exit":
        break
    
    # Append user message to history
    messages.append({"role": "user", "content": user_input})
    
    # Send FULL history each time — LLM remembers context
    response = client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=messages
    )
    
    assistant_reply = response.choices[0].message.content
    
    # Append assistant response to history
    messages.append({"role": "assistant", "content": assistant_reply})
    
    print(f"Assistant: {assistant_reply}")
```

**Key insight:** The LLM is stateless — it doesn't "remember" anything between calls. Memory must be simulated by resending the conversation history each time.

---

## Common Errors & Fixes

| Error | Cause | Fix |
|-------|-------|-----|
| `ModuleNotFoundError: dotenv` | Package not installed | `pip install python-dotenv` |
| `ValueError: base_url is required` | `.env` not loaded or key missing | Check `.env` exists, call `load_dotenv()` first |
| Env vars not found | Wrong file name/location | Default is `.env` in current dir |
| `.env` committed to Git | Missing `.gitignore` entry | Add `.env` to `.gitignore` |
| Infinite loop on empty input | No validation | Add strip/check for empty input |

---

## 05. Give Your AI Assistant Memory | Conversation History (26:36)

summaries advanced ai tutorial transcript in details along with useful code examples and diagrams


