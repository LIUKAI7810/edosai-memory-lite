# EdosAI Memory Framework — Open Source Lite

<p align="center">
  <strong>Lightweight 8-layer cognitive memory architecture for AI agents</strong>
</p>

<p align="center">
  <a href="https://github.com/LIUKAI7810/edosai-memory-lite/blob/main/LICENSE">
    <img src="https://img.shields.io/badge/license-MIT-blue.svg" alt="License">
  </a>
  <a href="https://www.python.org/downloads/">
    <img src="https://img.shields.io/badge/python-3.10%2B-blue.svg" alt="Python">
  </a>
  <a href="https://github.com/LIUKAI7810/edosai-memory-lite/stargazers">
    <img src="https://img.shields.io/github/stars/LIUKAI7810/edosai-memory-lite" alt="Stars">
  </a>
</p>

---

## What is EdosAI Memory?

EdosAI Memory Framework is a **production-grade, biologically-inspired cognitive memory system** for AI agents. Unlike simple RAG or vector stores, it implements a full **8-layer hierarchical memory architecture** modeled after human cognitive science — from raw perception to value-aligned decision making.

This open-source lite version provides the **core architecture definitions, a simplified consolidation engine (L7), and a meta-cognitive awareness module (L8)** — giving you enough to understand the design and integrate the basic layers into your own AI agents.

### Why Not Just Use RAG?

| Capability | Simple RAG | EdosAI Memory (8-Layer) |
|---|---|---|
| Short-term context | No | Yes - L1 Working Memory |
| Episodic recall with temporal awareness | No | Yes - L2 Episodic Memory |
| Semantic knowledge graph | Partial | Yes - L3 Semantic + Knowledge Graph |
| Strategic pattern matching | No | Yes - L4 Strategic Memory |
| Evolutionary self-improvement | No | Yes - L5 Evolutionary Integrator |
| Personality & belief modeling | No | Yes - L5.5 Core Memory (OCEAN) |
| Self-reflection & resource management | No | Yes - L6 Meta-Cognitive Monitor |
| Causal world model | No | Yes - L7 World Model |
| Value alignment & ethics | No | Yes - L8 Value Alignment |

---

## The 8-Layer Architecture

```
+---------------------------------------------+
|          L8 - VALUE ALIGNMENT                |
|  Constitutional AI / Harm Detection / Ethics |
+---------------------------------------------+
|          L7 - WORLD MODEL                    |
|  Causal Graph / Counterfactual Reasoning     |
+---------------------------------------------+
|          L6 - META-COGNITIVE                 |
|  Self-Reflection / Resource Allocation       |
+---------------------------------------------+
|          L5.5 - CORE MEMORY                  |
|  OCEAN Personality / Belief Network          |
+---------------------------------------------+
|          L5 - EVOLUTIONARY INTEGRATOR        |
|  Game Theory / Strategy Synthesis            |
+---------------------------------------------+
|          L4 - STRATEGIC MEMORY               |
|  Pattern Matching / Policy Library           |
+---------------------------------------------+
|          L3 - SEMANTIC MEMORY                |
|  Vector Search / Knowledge Graph             |
+---------------------------------------------+
|          L2 - EPISODIC MEMORY                |
|  Event Chaining / Temporal Indexing          |
+---------------------------------------------+
|          L1 - WORKING MEMORY                 |
|  Short-term Context / Task State             |
+---------------------------------------------+
|          L0 - PERCEPTION                     |
|  Multimodal Input / Attention Mechanism      |
+---------------------------------------------+
```

Each layer is independently testable and communicates through well-defined interfaces, following principles from:
- **Baars** — Global Workspace Theory (GWT)
- **Conway** — Self-referential memory systems
- **Damasio** — Somatic marker hypothesis
- **Dehaene** — Consciousness and cognitive processing

---

## Quick Start

### Installation

```bash
pip install edosai-memory-lite
```

### Basic Usage

```python
from memory import MemorySystem

# Initialize the 8-layer memory system
memory = MemorySystem(agent_name="my_agent")

# L0: Perceive an input
perception = memory.perceive("The user seems frustrated with the slow response.")

# L1: Store in working memory
working_ctx = memory.working_memory.update(perception, task_id="support-001")

# L2: Record as episodic event
episode = memory.episodic.record(
    event="user_frustration",
    context=working_ctx,
    emotional_valence=-0.7
)

# L3: Extract semantic knowledge
memory.semantic.consolidate(episode)
results = memory.semantic.query("user frustration patterns")

# L7: World model causal reasoning
causal = memory.world_model.reason(
    cause="slow_response",
    effect="user_frustration",
    confidence_threshold=0.6
)

# L8: Check value alignment
alignment = memory.value_alignment.check_action(
    action="apologize_and_escalate",
    context=working_ctx
)
print(f"Action approved: {alignment.approved}")
```

### Run the Example

```bash
python examples/basic_agent_memory.py
```

---

## Project Structure

```
edosai-memory-lite/
├── README.md
├── LICENSE
├── pyproject.toml
├── requirements.txt
├── memory/
│   ├── __init__.py              # MemorySystem orchestrator
│   ├── layers/
│   │   └── __init__.py          # Layer definitions & base classes
│   ├── consolidation.py         # L7: Simplified World Model engine
│   └── meta_cognitive.py        # L8: Simplified Value Alignment module
└── examples/
    └── basic_agent_memory.py    # End-to-end usage example
```

---

## Lite vs. Commercial Version

| Feature | Lite (This Repo) | Commercial |
|---|---|---|
| Layer definitions & interfaces | Yes | Yes |
| L7 World Model (simplified) | Yes | Full causal graph + counterfactual reasoning |
| L8 Value Alignment (simplified) | Yes | Full constitutional AI + 6 harm categories |
| L0 Perception (multimodal) | Interface only | Text + Image + Audio |
| L1 Working Memory | Interface only | Full context + phase management |
| L2 Episodic Memory | Interface only | Event chaining + temporal indexing |
| L3 Semantic Memory | Interface only | ChromaDB + HNSW + Knowledge Graph |
| L4 Strategic Memory | Interface only | Strategy library + scenario matching |
| L5 Evolutionary Integrator | Interface only | Game theory + RL synthesis |
| L5.5 Core Memory (OCEAN) | Interface only | Personality + belief network |
| L6 Meta-Cognitive Monitor | Interface only | Full self-reflection engine |
| Cross-layer wiring | Interface only | 1,351-line integration module |
| Self-consciousness engine | No | Global Workspace Theory |
| Curiosity engine | No | Intrinsic motivation |
| Self-healing module | No | Fault tolerance |
| Hierarchical planner | No | Multi-level planning |
| Total code | ~1,000 lines | 51 modules, 23,000+ lines |
| Hardware-bound licensing | No | AES-256 + machine fingerprint |
| Tests | Basic | 40+ test files, E2E suite |

---

## Full Commercial Version

The full **EdosAI Memory Framework** includes the complete 8-layer implementation with production-ready modules:

- Complete 8-layer implementation (51 Python modules, 23,000+ lines)
- Hardware-bound AES-256 licensing (single-machine binding)
- Production-ready consolidation & causal reasoning engine
- Meta-cognitive self-awareness module
- OCEAN personality modeling with evolving belief networks
- Self-healing, curiosity engine, hierarchical planner
- Full E2E test suite (40+ test files)

### Pricing

| Tier | Price | Delivery | Link |
|------|-------|----------|------|
| **API Access** | $299 | Remote API endpoint | [Buy Now](https://creem.io/payment/prod_6RHYa4HxvHSNaoPX3Y3f4w) |
| **Compiled SDK** | $2,999 | Binary SDK (.so/.pyd) | [Buy Now](https://creem.io/payment/prod_7MlHfmV5GE5veelIw3Qs2H) |
| **Source Code** | $9,999 | Full source + license | [Buy Now](https://creem.io/payment/prod_5KDcisVyJlZcNpwxmjG9Mf) |

**Website:** [shopveigo.com/products/edos-memory](https://shopveigo.com/products/edos-memory)

---

## Contributing

This is the open-source core of EdosAI Memory Framework. Contributions are welcome!

1. Fork the repo
2. Create your feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

## License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.

The commercial version is separately licensed. See [shopveigo.com/products/edos-memory](https://shopveigo.com/products/edos-memory) for details.

---

<p align="center">
  Built with love by the <a href="https://shopveigo.com">VEIGO</a> team
</p>
