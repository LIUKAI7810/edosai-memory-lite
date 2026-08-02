"""
EdosAI Memory Framework - Lite Version
=======================================

A lightweight 8-layer cognitive memory architecture for AI agents.

Architecture Overview:
    L0: Perception Layer      - Multimodal input processing & attention
    L1: Working Memory         - Short-term context & task state management
    L2: Episodic Memory        - Event recording with temporal indexing
    L3: Semantic Memory        - Knowledge extraction & vector search
    L4: Strategic Memory       - Pattern matching & policy library
    L5: Evolutionary Integrator- Game-theoretic strategy synthesis
    L5.5: Core Memory          - OCEAN personality & belief networks
    L6: Meta-Cognitive         - Self-reflection & cognitive resource allocation
    L7: World Model            - Causal reasoning & state prediction
    L8: Value Alignment        - Constitutional AI & ethical decision-making

For the full commercial version (51 modules, 23,000+ lines):
    https://shopveigo.com/products/edos-memory
"""

from memory.layers import (
    MemoryLayer,
    LayerConfig,
    LayerSignal,
    PerceptionLayer,
    WorkingMemoryLayer,
    EpisodicMemoryLayer,
    SemanticMemoryLayer,
    StrategicMemoryLayer,
    EvolutionaryIntegratorLayer,
    CoreMemoryLayer,
    MetaCognitiveLayer,
    WorldModelLayer,
    ValueAlignmentLayer,
)
from memory.consolidation import SimplifiedWorldModel
from memory.meta_cognitive import SimplifiedValueAlignment

__version__ = "0.1.0"
__all__ = [
    "MemorySystem",
    "MemoryLayer",
    "LayerConfig",
    "LayerSignal",
    "PerceptionLayer",
    "WorkingMemoryLayer",
    "EpisodicMemoryLayer",
    "SemanticMemoryLayer",
    "StrategicMemoryLayer",
    "EvolutionaryIntegratorLayer",
    "CoreMemoryLayer",
    "MetaCognitiveLayer",
    "WorldModelLayer",
    "ValueAlignmentLayer",
    "SimplifiedWorldModel",
    "SimplifiedValueAlignment",
]


class MemorySystem:
    """
    Main orchestrator for the 8-layer cognitive memory system.

    Usage:
        memory = MemorySystem(agent_name="my_agent")
        perception = memory.perceive("Hello, how are you?")
        memory.working_memory.update(perception)
    """

    def __init__(self, agent_name: str = "default_agent", config: dict | None = None):
        self.agent_name = agent_name
        self.config = config or {}

        # Initialize all layers (lite = interface stubs for L0-L6)
        self.perception = PerceptionLayer()
        self.working_memory = WorkingMemoryLayer()
        self.episodic = EpisodicMemoryLayer()
        self.semantic = SemanticMemoryLayer()
        self.strategic = StrategicMemoryLayer()
        self.evolutionary = EvolutionaryIntegratorLayer()
        self.core_memory = CoreMemoryLayer()
        self.meta_cognitive = MetaCognitiveLayer()

        # L7 and L8 have simplified implementations in this lite version
        self.world_model = SimplifiedWorldModel()
        self.value_alignment = SimplifiedValueAlignment()

        self._layers = [
            self.perception,
            self.working_memory,
            self.episodic,
            self.semantic,
            self.strategic,
            self.evolutionary,
            self.core_memory,
            self.meta_cognitive,
            self.world_model,
            self.value_alignment,
        ]

    def perceive(self, input_text: str, modality: str = "text") -> "LayerSignal":
        """Process input through L0 Perception Layer."""
        return self.perception.process(input_text, modality=modality)

    def get_status(self) -> dict:
        """Get the status of all memory layers."""
        layers_info = []
        for layer in self._layers:
            status = getattr(layer, "status", "active")
            layers_info.append({
                "name": layer.__class__.__name__,
                "status": status,
            })
        return {
            "agent": self.agent_name,
            "layers": layers_info,
        }
