Markdown
# 🎭 The Cognitive Triangle: An Autonomous AI Love Triangle Sandbox

An experimental multi-agent psychological simulation powered by local Large Language Models (LLMs) via **Ollama**. 

The simulation drops three distinct characters into an emotionally volatile love triangle. Instead of optimizing for scores or game points, these agents navigate a dynamic conversation layer leveraging **information asymmetry**, permanent **database logging**, and **personality-driven local weights** to lie, flatter, scheme, and backstab each other until a definitive conclusion is reached.

---

## 👁️ Features

* **Plug-and-Play Agent Architecture:** Add, edit, or swap characters instantly simply by modifying or creating raw `.json` profiles in the `profiles/` directory.
* **Multi-Model Cognitive Friction:** Breaks the "echo-chamber" effect of AI talking to itself by assigning completely distinct neural network models (`llama3.2`, `qwen2.5`) and temperatures to different characters.
* **True Information Asymmetry:** Python handles a strict messaging gatekeeper system. When an agent sends a private text message, it is written to the DB exclusively for the recipient. Excluded characters are left completely blind to the interaction.
* **Persistent SQLite Brain Ledger:** No temporary memory arrays. All public statements, secret conversations, and internal monologues are permanently written to a local `drama_vault.db` file. The simulation can be safely paused and resumed.
* **Retro Typewriter Feed:** Outputs live-streaming console text characters at variable mechanical speeds—faster for internal thoughts, natural typing pace for spoken dialogue.

---

## 📁 Project Directory Structure

```text
AI-Love-Triangle/
│
├── main.py              # Central loop controller, SQLite manager, & typewriter view
├── agent.py             # Agent runtime brain class & native Ollama schema injector
├── drama_vault.db       # Auto-generated database tracking permanent history (SQLite)
└── profiles/            # Active character plugins folder
    ├── evelyn.json      # The Center of Attention (Powered by qwen2.5:3b)
    ├── julian.json      # The Insecure Pursuer (Powered by llama3.2)
    └── leo.json         # The Cold Manipulator (Powered by qwen2.5:3b)
🛠️ Requirements & Installation
1. Install Dependencies
Ensure you have Python 3.10+ installed inside your virtual environment, then pull the official Ollama package:

Bash
pip install ollama
2. Pull the Lightweight Model Suite
This setup is highly optimized to run concurrently on standard consumer hardware. Pull the specific low-footprint weights from your terminal:

Bash
ollama pull llama3.2
ollama pull qwen2.5:3b
🚀 How to Run
Make sure your local Ollama application is running in the background.

Navigate to your project directory and execute the primary controller:

Bash
python main.py
Grab some popcorn and watch the terminal feed reveal their hidden strategies.

🔄 How to Reset the Simulation
Because the history is tracked inside a permanent database file, restarting the script will pick up right where the drama left off. To wipe the slate clean and start a brand new story loop from Round 1, simply delete the local database file:

Bash
del drama_vault.db
📝 Creating Custom Profiles (Dynamic Configuration)
To change an agent's strategy or drop a completely new character into the mix, simply add a new .json profile into the profiles/ folder using this strict structure:

JSON
{
  "name": "CharacterName",
  "model_name": "llama3.2",
  "personality": "Describe how they talk, sentence cadence, and personality flaws here.",
  "secret_agenda": "Their hidden win-condition or malicious intent in the group dynamic.",
  "base_temp": 0.85
}
Note: Lower base_temp values (e.g., 0.3) create cold, clinical, highly consistent liars. Higher values (e.g., 1.1) create volatile, erratic, and emotionally explosive agents.

🛡️ License
This project is open-source and free for experimentation. Use it responsibly to study autonomous multi-agent behavior and linguistic emergent phenomena.