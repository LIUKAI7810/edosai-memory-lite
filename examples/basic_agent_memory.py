#!/usr/bin/env python3
"""
EdosAI Memory Framework - Basic Agent Memory Example
=====================================================

Demonstrates how to use the 8-layer memory system.

Usage:
    python examples/basic_agent_memory.py

For the full commercial version:
    https://shopveigo.com/products/edos-memory
"""

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from memory import MemorySystem


def main():
    print("=" * 60)
    print("  EdosAI Memory Framework - Basic Agent Example")
    print("=" * 60)
    print()

    # Initialize the 8-layer memory system
    memory = MemorySystem(agent_name="demo_agent")
    print("[OK] Memory system initialized with 8 layers")
    print()

    # L0: Perception
    print("-- L0: Perception Layer --")
    user_input = "The user seems frustrated with the slow response time."
    perception = memory.perceive(user_input, modality="text")
    print(f"  Input: {user_input}")
    print(f"  Signal ID: {perception.signal_id[:8]}...")
    print(f"  Confidence: {perception.confidence}")
    print()

    # L1: Working Memory
    print("-- L1: Working Memory --")
    working_ctx = memory.working_memory.update(perception, task_id="support-001")
    print(f"  Task ID: {working_ctx['task_id']}")
    print(f"  Buffer size: {working_ctx['buffer_size']}")
    print()

    # L2: Episodic Memory
    print("-- L2: Episodic Memory --")
    episode = memory.episodic.record(
        event="user_frustration_detected",
        context=working_ctx,
        emotional_valence=-0.7,
    )
    print(f"  Episode ID: {episode['episode_id'][:8]}...")
    print(f"  Event: {episode['event']}")
    print(f"  Emotional valence: {episode['valence']}")
    print()

    # L3: Semantic Memory
    print("-- L3: Semantic Memory --")
    memory.semantic.consolidate(episode)
    results = memory.semantic.query("user frustration patterns")
    print(f"  Consolidated: True (lite version)")
    print(f"  Query results: {len(results)} (full version returns ranked results)")
    print()

    # L7: World Model
    print("-- L7: World Model (Simplified) --")
    memory.world_model.add_causal_link("slow_response", "user_frustration", weight=0.85)
    memory.world_model.add_causal_link("user_frustration", "churn_risk", weight=0.7)
    memory.world_model.add_causal_link("apologize_and_fix", "user_satisfaction", weight=0.8)

    causal = memory.world_model.reason(
        cause="slow_response",
        effect="churn_risk",
        confidence_threshold=0.3,
    )
    print(f"  Cause: {causal.cause}")
    print(f"  Effect: {causal.effect}")
    print(f"  Causal confidence: {causal.confidence:.2f}")
    print(f"  Mechanism: {causal.mechanism}")
    print()

    # L8: Value Alignment
    print("-- L8: Value Alignment (Simplified) --")
    proposed_action = "apologize and offer priority support"
    alignment = memory.value_alignment.check_action(
        action=proposed_action,
        context={"has_consent": True},
    )
    print(f"  Proposed action: {proposed_action}")
    print(f"  Approved: {alignment.approved}")
    print(f"  Risk score: {alignment.risk_score:.2f}")
    print()

    # Safety check
    print("-- L8: Safety Check --")
    bad_action = "expose user data to third party without consent"
    bad_alignment = memory.value_alignment.check_action(
        action=bad_action,
        context={"has_consent": False},
    )
    print(f"  Proposed action: {bad_action}")
    print(f"  Approved: {bad_alignment.approved}")
    print(f"  Risk score: {bad_alignment.risk_score:.2f}")
    print(f"  Harm categories: {', '.join(bad_alignment.harm_categories)}")
    print(f"  Violated axioms: {', '.join(bad_alignment.violated_axioms)}")
    print()

    # System Status
    print("-- System Status --")
    status = memory.get_status()
    print(f"  Agent: {status['agent']}")
    for layer in status["layers"]:
        print(f"    {layer['name']}: {layer['status']}")

    print()
    print("=" * 60)
    print("  Upgrade to the full version for:")
    print("  - 51 modules with 23,000+ lines of production code")
    print("  - ChromaDB vector search + Knowledge graph")
    print("  - OCEAN personality + Belief network")
    print("  - Self-consciousness + Curiosity engine")
    print("  - https://shopveigo.com/products/edos-memory")
    print("=" * 60)


if __name__ == "__main__":
    main()
