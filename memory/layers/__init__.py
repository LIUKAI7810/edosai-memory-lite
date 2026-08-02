"""
EdosAI Memory Framework - Layer Definitions
=============================================

Defines the base classes and interfaces for all 8 memory layers.

References:
    - Baars, B.J. (1988). A Cognitive Theory of Consciousness.
    - Conway, M.A. (2005). Memory and the self.
    - Damasio, A.R. (1994). Descartes Error.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Any, Optional
import time
import uuid


class LayerStatus(str, Enum):
    """Status of a memory layer."""
    IDLE = "idle"
    PROCESSING = "processing"
    ACTIVE = "active"
    ERROR = "error"
    NOT_IMPLEMENTED = "not_implemented"


@dataclass
class LayerConfig:
    """Configuration for a memory layer."""
    name: str
    enabled: bool = True
    max_capacity: int = 1000
    decay_rate: float = 0.01
    priority: int = 0
    metadata: dict = field(default_factory=dict)


@dataclass
class LayerSignal:
    """
    Signal passed between memory layers.

    Attributes:
        signal_id: Unique identifier
        source_layer: Originating layer name
        target_layer: Destination layer name (or "broadcast")
        content: The actual data payload
        emotional_valence: -1.0 (negative) to 1.0 (positive)
        confidence: 0.0 to 1.0
        timestamp: Unix timestamp
        metadata: Additional structured data
    """
    signal_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    source_layer: str = ""
    target_layer: str = ""
    content: Any = None
    emotional_valence: float = 0.0
    confidence: float = 1.0
    timestamp: float = field(default_factory=time.time)
    metadata: dict = field(default_factory=dict)


class MemoryLayer:
    """
    Abstract base class for all memory layers.
    Each layer must implement process() and communicate().
    """

    def __init__(self, config: Optional[LayerConfig] = None):
        self.config = config or LayerConfig(name=self.__class__.__name__)
        self._status = LayerStatus.NOT_IMPLEMENTED

    @property
    def status(self) -> str:
        return self._status.value

    def process(self, input_data: Any, **kwargs) -> LayerSignal:
        """Process input and return a signal. Override in subclasses."""
        return LayerSignal(
            source_layer=self.config.name,
            content=input_data,
            metadata={"note": "Lite version - full implementation in commercial edition"},
        )

    def communicate(self, signal: LayerSignal) -> Optional[LayerSignal]:
        """Handle inter-layer communication. Override in subclasses."""
        return None


class PerceptionLayer(MemoryLayer):
    """
    L0: Perception Layer
    Processes multimodal input (text, image, audio) and applies attention mechanisms.
    Commercial: text/image/audio perception, attention mechanism, saliency scoring.
    """
    def __init__(self):
        super().__init__(LayerConfig(name="L0_Perception"))
        self._status = LayerStatus.IDLE

    def process(self, input_data: str, modality: str = "text", **kwargs) -> LayerSignal:
        self._status = LayerStatus.PROCESSING
        signal = LayerSignal(
            source_layer="L0_Perception",
            target_layer="L1_WorkingMemory",
            content={"text": input_data, "modality": modality},
            confidence=0.8,
            metadata={"lite_version": True},
        )
        self._status = LayerStatus.ACTIVE
        return signal


class WorkingMemoryLayer(MemoryLayer):
    """
    L1: Working Memory
    Maintains short-term context, manages conversation phases, tracks task state.
    Commercial: sliding window, phase detection, capacity-limited buffer.
    """
    def __init__(self):
        super().__init__(LayerConfig(name="L1_WorkingMemory"))
        self._status = LayerStatus.IDLE
        self._buffer: list[LayerSignal] = []

    def update(self, signal: LayerSignal, task_id: str = "default") -> dict:
        self._buffer.append(signal)
        return {
            "task_id": task_id,
            "buffer_size": len(self._buffer),
            "latest_signal": signal.signal_id,
        }


class EpisodicMemoryLayer(MemoryLayer):
    """
    L2: Episodic Memory
    Records and retrieves specific events with temporal and contextual indexing.
    Commercial: event chain linking, temporal decay, emotional tagging.
    """
    def __init__(self):
        super().__init__(LayerConfig(name="L2_EpisodicMemory"))
        self._status = LayerStatus.IDLE
        self._episodes: list[dict] = []

    def record(self, event: str, context: dict, emotional_valence: float = 0.0) -> dict:
        episode = {
            "event": event,
            "context": context,
            "valence": emotional_valence,
            "timestamp": time.time(),
            "episode_id": str(uuid.uuid4()),
        }
        self._episodes.append(episode)
        return episode


class SemanticMemoryLayer(MemoryLayer):
    """
    L3: Semantic Memory
    Extracts and stores generalized knowledge from episodic inputs.
    Commercial: ChromaDB vector storage, HNSW indexing, knowledge graph.
    """
    def __init__(self):
        super().__init__(LayerConfig(name="L3_SemanticMemory"))
        self._status = LayerStatus.IDLE

    def consolidate(self, episode: dict) -> None:
        pass

    def query(self, question: str, top_k: int = 5) -> list:
        return []


class StrategicMemoryLayer(MemoryLayer):
    """
    L4: Strategic Memory
    Maintains a library of learned strategies matched to situation patterns.
    Commercial: strategy library, situation-pattern matching, auto-refinement.
    """
    def __init__(self):
        super().__init__(LayerConfig(name="L4_StrategicMemory"))
        self._status = LayerStatus.IDLE


class EvolutionaryIntegratorLayer(MemoryLayer):
    """
    L5: Evolutionary Integrator
    Uses game-theoretic principles to synthesize strategies across layers.
    Commercial: evolutionary game theory, Nash equilibrium, RL optimization.
    """
    def __init__(self):
        super().__init__(LayerConfig(name="L5_EvolutionaryIntegrator"))
        self._status = LayerStatus.IDLE


class CoreMemoryLayer(MemoryLayer):
    """
    L5.5: Core Memory
    Maintains the agent personality model (OCEAN) and evolving belief network.
    Commercial: OCEAN personality, Bayesian belief network, user relationship model.
    """
    def __init__(self):
        super().__init__(LayerConfig(name="L5.5_CoreMemory"))
        self._status = LayerStatus.IDLE


class MetaCognitiveLayer(MemoryLayer):
    """
    L6: Meta-Cognitive Layer
    Monitors activity across all layers and manages cognitive resource allocation.
    Commercial: cross-layer monitoring, resource optimizer, self-reflection engine.
    """
    def __init__(self):
        super().__init__(LayerConfig(name="L6_MetaCognitive"))
        self._status = LayerStatus.IDLE


class WorldModelLayer(MemoryLayer):
    """
    L7: World Model Layer
    Builds and maintains a causal model of the agent environment.
    Commercial: causal graph with do-calculus, counterfactual reasoning, Monte Carlo.
    """
    def __init__(self):
        super().__init__(LayerConfig(name="L7_WorldModel"))
        self._status = LayerStatus.IDLE


class ValueAlignmentLayer(MemoryLayer):
    """
    L8: Value Alignment Layer
    Ensures all agent actions align with constitutional AI principles.
    Commercial: constitutional AI, 6-category harm detection, value drift monitoring.
    """
    def __init__(self):
        super().__init__(LayerConfig(name="L8_ValueAlignment"))
        self._status = LayerStatus.IDLE
