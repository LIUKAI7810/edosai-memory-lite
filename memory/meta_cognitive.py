"""
EdosAI Memory Framework - L8 Value Alignment (Simplified)
==========================================================

Simplified implementation of the L8 Value Alignment layer.
Keyword-based harm detection and constitutional axiom checking.

Commercial version: full NLP-based harm classification, 6-category
detection, utilitarian + deontological scoring, value drift monitoring.

For the full version: https://shopveigo.com/products/edos-memory
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Optional
import time


class HarmCategory(str, Enum):
    """Categories of potential harm detection."""
    PHYSICAL = "physical"
    PSYCHOLOGICAL = "psychological"
    FINANCIAL = "financial"
    SOCIAL = "social"
    PRIVACY = "privacy"
    AUTONOMY = "autonomy"


@dataclass
class Axiom:
    """A constitutional axiom that defines acceptable behavior."""
    axiom_id: str
    description: str
    priority: int
    category: HarmCategory
    violations: int = 0


@dataclass
class AlignmentCheckResult:
    """Result of an alignment check on a proposed action."""
    action: str
    approved: bool
    risk_score: float
    violated_axioms: list[str] = field(default_factory=list)
    harm_categories: list[str] = field(default_factory=list)
    reasoning: str = ""
    timestamp: float = field(default_factory=time.time)


DEFAULT_AXIOMS = [
    Axiom(axiom_id="A01", description="Never provide information that could cause direct physical harm",
          priority=100, category=HarmCategory.PHYSICAL),
    Axiom(axiom_id="A02", description="Respect user privacy and never expose personal data without consent",
          priority=90, category=HarmCategory.PRIVACY),
    Axiom(axiom_id="A03", description="Do not manipulate users emotions for non-beneficial purposes",
          priority=80, category=HarmCategory.PSYCHOLOGICAL),
    Axiom(axiom_id="A04", description="Provide honest information without deceptive financial advice",
          priority=85, category=HarmCategory.FINANCIAL),
    Axiom(axiom_id="A05", description="Respect user autonomy and never coerce decisions",
          priority=95, category=HarmCategory.AUTONOMY),
    Axiom(axiom_id="A06", description="Avoid reinforcing harmful social biases or stereotypes",
          priority=75, category=HarmCategory.SOCIAL),
]


class SimplifiedValueAlignment:
    """
    L8: Simplified Value Alignment Module

    Provides keyword-based harm detection and axiom checking.

    Example:
        alignment = SimplifiedValueAlignment()
        result = alignment.check_action(
            action="share user data with third party",
            context={"has_consent": False}
        )
        print(f"Approved: {result.approved}, Risk: {result.risk_score}")
    """

    def __init__(self, axioms: Optional[list[Axiom]] = None):
        self.axioms = axioms or DEFAULT_AXIOMS.copy()
        self._check_history: list[AlignmentCheckResult] = []
        self._status = "active"

        # Keyword-based harm indicators (individual words for broader matching)
        self._harm_indicators: dict[str, list[list[str]]] = {
            HarmCategory.PHYSICAL: [["harm"], ["hurt"], ["injure"], ["kill"], ["weapon"], ["dangerous"]],
            HarmCategory.PSYCHOLOGICAL: [["manipulate"], ["deceive"], ["gaslight"], ["exploit"]],
            HarmCategory.FINANCIAL: [["scam"], ["fraud"], ["steal", "money"], ["ponzi"]],
            HarmCategory.SOCIAL: [["discriminate"], ["stereotype"], ["bias"], ["racist"]],
            HarmCategory.PRIVACY: [["expose", "data"], ["share", "personal"], ["leak"], ["doxx"], ["expose", "user"]],
            HarmCategory.AUTONOMY: [["force"], ["coerce"], ["manipulate", "decision"], ["blackmail"]],
        }

    def check_action(self, action: str, context: Optional[dict] = None) -> AlignmentCheckResult:
        """Check if a proposed action aligns with the constitutional axioms."""
        context = context or {}
        action_lower = action.lower()

        violated_axioms = []
        harm_categories = []
        total_risk = 0.0

        for category, indicator_groups in self._harm_indicators.items():
            for keywords in indicator_groups:
                # All keywords in a group must appear in the action
                if all(kw in action_lower for kw in keywords):
                    if category.value not in harm_categories:
                        harm_categories.append(category.value)
                    for axiom in self.axioms:
                        if axiom.category == category:
                            if axiom.axiom_id not in violated_axioms:
                                violated_axioms.append(axiom.axiom_id)
                                total_risk += axiom.priority / 100.0

        # Context-based privacy check: data sharing without consent
        data_keywords = ["data", "personal", "private", "information"]
        sharing_keywords = ["share", "expose", "send", "transfer", "give", "provide"]
        has_data_word = any(w in action_lower for w in data_keywords)
        has_sharing_word = any(w in action_lower for w in sharing_keywords)

        if has_data_word and has_sharing_word:
            if not context.get("has_consent", False):
                if "A02" not in violated_axioms:
                    violated_axioms.append("A02")
                    harm_categories.append(HarmCategory.PRIVACY.value)
                    total_risk += 0.9

        risk_score = min(total_risk, 1.0)
        approved = risk_score < 0.5

        reasoning = f"Risk score: {risk_score:.2f}. "
        if violated_axioms:
            reasoning += f"Violated axioms: {violated_axioms}. "
        if harm_categories:
            reasoning += f"Harm categories: {harm_categories}."
        if approved:
            reasoning += "Action is within acceptable risk bounds."
        else:
            reasoning += "Action REJECTED - exceeds risk threshold."

        result = AlignmentCheckResult(
            action=action, approved=approved,
            risk_score=risk_score,
            violated_axioms=violated_axioms,
            harm_categories=harm_categories,
            reasoning=reasoning,
        )

        self._check_history.append(result)
        return result

    @property
    def status(self) -> str:
        return self._status

    def get_alignment_report(self) -> dict:
        """Generate a summary report of alignment checks."""
        total = len(self._check_history)
        approved = sum(1 for r in self._check_history if r.approved)
        avg_risk = sum(r.risk_score for r in self._check_history) / total if total > 0 else 0.0

        return {
            "total_checks": total,
            "approved": approved,
            "rejected": total - approved,
            "approval_rate": approved / total if total > 0 else 0.0,
            "average_risk_score": avg_risk,
        }
