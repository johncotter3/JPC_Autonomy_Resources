# JPC Autonomy Resources

Practical notebooks for building local AI workflows that are inspectable, constrained, and useful beyond a demo. The collection moves from core concepts to professional agents and browser automation, with runnable examples built around Python, Ollama, Nemotron 3, and MCP.

These are the source notebooks published through the [JPC Autonomy and AI Advisory resource library](https://www.jpcautonomy.com/resources/).

## Notebook guide

| Notebook | What it covers | Best for | Runtime |
| --- | --- | --- | --- |
| [Embeddings From Basics to Real Applications](embeddings_basics_to_real_applications.ipynb) | Vectors, cosine similarity, semantic search, routing, recommendations, duplicate detection, clustering, retrieval, and evaluation | Starting with embeddings before adopting a model API | Python standard library only |
| [Nemotron3 + Ollama for Working Professionals](nemotron3-ollama-professional-agents.ipynb) | Reusable skills, safe workspace tools, structured output, tool-calling agents, SQLite memory, specialist agents, multi-agent workflows, sub-agents, and MCP | Building local assistants around real professional workflows | Python, Ollama, Nemotron 3, and notebook-installed packages |
| [Reliable Agentic Browser Framework](nemotron3_browser_use_reliable_agentic_framework.ipynb) | Task contracts, domain and action gates, evidence logs, approval controls, retries, browser-use tools, specialist agents, and MCP integration | Building browser agents that need more control than a one-shot prompt | Python 3.11+, Ollama, Nemotron 3, browser-use, and Chromium |
| [Cosmos 3 Edge Local Physical AI Lab](cosmos3-edge-local-physical-ai-lab.ipynb) | Grounded robot planning, counterfactual world branches, temporal action maps, predict-critic-revise physics checks, and optional world generation | Exploring physical AI with a local single-GPU world model | WSL2/Linux, Python 3.13, NVIDIA GPU, Transformers 5.11+, and Cosmos3-Edge |

If you are new to the collection, start with the embeddings notebook. Move to the professional-agents notebook for local tool use and memory, then use the browser framework when the workflow needs web interaction.

## Quick start

1. Clone the repository and enter it.

   ```bash
   git clone https://github.com/johncotter3/JPC_Autonomy_Resources.git
   cd JPC_Autonomy_Resources
   ```

2. Create a virtual environment.

   ```bash
   python -m venv .venv
   ```

3. Activate the environment on Windows PowerShell:

   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```

   Or on macOS and Linux:

   ```bash
   source .venv/bin/activate
   ```

4. Install and start JupyterLab.

   ```bash
   python -m pip install --upgrade pip jupyterlab
   jupyter lab
   ```

Open a notebook from the table above and run it from top to bottom. Each notebook states its own prerequisites and keeps setup close to the code that needs it.

## Running the local-agent notebooks

The two Nemotron notebooks expect [Ollama](https://ollama.com/) to be installed and running. Pull the default model before opening them:

```bash
ollama pull nemotron3:33b
ollama serve
```

The professional-agents notebook includes an install cell for its Python dependencies. The browser framework keeps installation behind an explicit `RUN_INSTALL = False` guard; change it to `True` for the first setup run, or install its dependencies from a terminal:

```bash
python -m pip install -U browser-use ollama python-dotenv pydantic pandas nest_asyncio rich requests beautifulsoup4 mcp
browser-use install
```

Browser automation can click, type, download, and submit forms. Keep the notebook's dry-run mode, domain allowlist, action gates, and approval checks enabled until you have reviewed the target workflow.

## Running the Cosmos 3 notebook

The Cosmos 3 lab uses NVIDIA's open `nvidia/Cosmos3-Edge` checkpoint. Edge is the compact 4B member of the family and the recommended starting point for single-GPU inference. Unlike the Ollama notebooks, its supported local stack is Linux; Windows users should open the repository from Ubuntu under WSL2.

The notebook contains the complete environment commands. In brief, create its Python 3.13 environment, install the CUDA-backed PyTorch and Transformers dependencies, accept the model terms on Hugging Face, run `hf auth login`, and select the **Cosmos 3 Edge (local GPU)** kernel. The model runs by default. To inspect or validate the notebook without loading the checkpoint, start Jupyter with:

```bash
COSMOS3_RUN_MODEL=0 jupyter lab
```

The first model run downloads the checkpoint plus several small teaching assets from NVIDIA's official Cosmos reasoner cookbook. Prompts, responses, asset hashes, overlays, timelines, and the final run check are saved under `cosmos3_lab_outputs/`. The optional image-to-video extension requires a separate [Cosmos Framework](https://github.com/NVIDIA/cosmos-framework) environment and stays disabled until `COSMOS3_RUN_GENERATOR=1` is set.

## Demo professional workspace

`professional_workspace/` is a synthetic company workspace used by the professional-agents notebook. It contains fake calendar events, CRM accounts, emails, policies, meetings, sales data, tasks, and report outputs. It lets the examples exercise realistic tools without connecting to a real email account, calendar, CRM, or finance system.

The companion [`professional_mcp_server.py`](professional_mcp_server.py) exposes that workspace through MCP tools for document search, file reading, account lookup, task listing, sales-pipeline summaries, and report writing. MCP clients normally launch it over standard input/output:

```bash
python professional_mcp_server.py
```

Do not replace the synthetic workspace with company data until you have reviewed the tool permissions, output paths, retention needs, and approval boundaries.

## Configuration reference

| Variable | Default | Used by |
| --- | --- | --- |
| `OLLAMA_MODEL` | `nemotron3:33b` | Both Nemotron notebooks |
| `OLLAMA_HOST` | `http://localhost:11434` | Both Nemotron notebooks |
| `PRO_WORKSPACE` | `professional_workspace` | Professional workspace and MCP server |
| `AGENT_WORKDIR` | `nemotron3_browser_use_workspace` | Browser framework logs, memory, screenshots, reports, and downloads |
| `BROWSER_HEADLESS` | `false` | Browser framework launch mode |

## Repository map

```text
.
├── embeddings_basics_to_real_applications.ipynb
├── cosmos3-edge-local-physical-ai-lab.ipynb
├── nemotron3-ollama-professional-agents.ipynb
├── nemotron3_browser_use_reliable_agentic_framework.ipynb
├── professional_mcp_server.py
└── professional_workspace/
    ├── calendar/      # Synthetic events
    ├── crm/           # Synthetic accounts
    ├── docs/          # Plans and templates
    ├── emails/        # Synthetic messages
    ├── finance/       # Example expenses
    ├── meetings/      # Example transcripts
    ├── outputs/       # Generated drafts and reports
    ├── policies/      # Example policy documents
    ├── sales/         # Example pipeline data
    └── tasks/         # Synthetic task tracker
```

## Design intent

The examples favor visible state, small tools, structured outputs, audit trails, and explicit approval gates. That adds more setup than a minimal agent demo, but it makes failures easier to inspect and risky actions easier to stop. The notebooks are educational reference implementations, not a drop-in production control plane.

## License

This repository does not currently include a license. Contact the repository owner before redistributing or incorporating the material into another project.
