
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

summaries advanced ai tutorial transcript in details along with useful code examples and diagrams


