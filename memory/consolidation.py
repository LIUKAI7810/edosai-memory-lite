"""
EdosAI Memory Framework - L7 World Model (Simplified)
======================================================

Simplified implementation of the L7 World Model layer.
Builds causal models and performs forward-chaining causal reasoning.

Commercial version: full SCM engine with do-calculus, counterfactual
reasoning, Monte Carlo state prediction, and ontology knowledge base.

For the full version: https://shopveigo.com/products/edos-memory
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Optional
from collections import deque
import time
import uuid


@dataclass
class CausalNode:
    """A node in the causal graph representing a world state variable."""
    node_id: str = field(default_factory=lambda: str(uuid.uuid4())[:8])
    name: str = ""
    value: Any = None
    confidence: float = 1.0
    last_updated: float = field(default_factory=time.time)
    parents: list[str] = field(default_factory=list)
    children: list[str] = field(default_factory=list)


@dataclass
class CausalEdge:
    """A directed causal relationship between two nodes."""
    source_id: str = ""
    target_id: str = ""
    weight: float = 1.0
    relationship_type: str = "causal"
    evidence_count: int = 0


@dataclass
class CausalReasoningResult:
    """Result of a causal reasoning operation."""
    cause: str
    effect: str
    confidence: float
    mechanism: str
    alternatives: list[str] = field(default_factory=list)
    evidence: list[dict] = field(default_factory=list)


class SimplifiedWorldModel:
    """
    L7: Simplified World Model Engine

    Provides basic causal graph construction and forward-chaining
    causal reasoning via BFS path tracing.

    Example:
        model = SimplifiedWorldModel()
        model.add_causal_link("slow_response", "user_frustration", weight=0.85)
        model.add_causal_link("user_frustration", "churn_risk", weight=0.7)
        result = model.reason(cause="slow_response", effect="churn_risk")
        print(f"Confidence: {result.confidence}")
    """

    def __init__(self):
        self.nodes: dict[str, CausalNode] = {}
        self.edges: list[CausalEdge] = []
        self._history: list[dict] = []

    @property
    def status(self) -> str:
        return "active"

    def add_node(self, name: str, value: Any = None) -> CausalNode:
        """Add a state variable to the world model."""
        existing = [n for n in self.nodes.values() if n.name == name]
        if existing:
            return existing[0]
        node = CausalNode(name=name, value=value)
        self.nodes[node.node_id] = node
        return node

    def add_causal_link(self, cause: str, effect: str, weight: float = 1.0) -> CausalEdge:
        """Add a causal relationship between two state variables."""
        cause_node = self.add_node(cause)
        effect_node = self.add_node(effect)

        edge = CausalEdge(
            source_id=cause_node.node_id,
            target_id=effect_node.node_id,
            weight=weight,
            relationship_type="causal",
        )
        self.edges.append(edge)
        cause_node.children.append(effect_node.node_id)
        effect_node.parents.append(cause_node.node_id)
        return edge

    def reason(self, cause: str, effect: str, confidence_threshold: float = 0.5) -> CausalReasoningResult:
        """
        Perform forward-chaining causal reasoning via BFS.
        Traces causal paths and computes cumulative confidence.
        """
        cause_nodes = [n for n in self.nodes.values() if n.name == cause]
        effect_nodes = [n for n in self.nodes.values() if n.name == effect]

        if not cause_nodes or not effect_nodes:
            return CausalReasoningResult(cause=cause, effect=effect, confidence=0.0, mechanism="no_data")

        cause_node = cause_nodes[0]
        effect_node = effect_nodes[0]

        path = self._find_causal_path(cause_node.node_id, effect_node.node_id)

        if path:
            cumulative_confidence = 1.0
            for i in range(len(path) - 1):
                edge = self._get_edge(path[i], path[i + 1])
                if edge:
                    cumulative_confidence *= edge.weight

            mechanism = " -> ".join(
                self.nodes[nid].name for nid in path if nid in self.nodes
            )
            result = CausalReasoningResult(
                cause=cause, effect=effect,
                confidence=cumulative_confidence,
                mechanism=mechanism,
            )
        else:
            result = CausalReasoningResult(
                cause=cause, effect=effect,
                confidence=0.0, mechanism="no_path_found",
            )

        self._history.append({
            "cause": cause, "effect": effect,
            "confidence": result.confidence,
            "timestamp": time.time(),
        })
        return result

    def _find_causal_path(self, start_id: str, end_id: str) -> list[str]:
        """BFS to find a causal path between two nodes."""
        visited = set()
        queue = deque([(start_id, [start_id])])

        while queue:
            current, path = queue.popleft()
            if current == end_id:
                return path
            if current in visited:
                continue
            visited.add(current)
            node = self.nodes.get(current)
            if node:
                for child_id in node.children:
                    if child_id not in visited:
                        queue.append((child_id, path + [child_id]))
        return []

    def _get_edge(self, source_id: str, target_id: str) -> Optional[CausalEdge]:
        for edge in self.edges:
            if edge.source_id == source_id and edge.target_id == target_id:
                return edge
        return None

    def get_graph_summary(self) -> dict:
        """Get a summary of the current world model."""
        return {
            "nodes": len(self.nodes),
            "edges": len(self.edges),
            "reasoning_history_count": len(self._history),
        }
