"""
SentinelAI Policy Enforcement Engine
Backend-authoritative: all security decisions are made here.
LLM and frontend output cannot override these controls.
"""
from typing import Optional
from dataclasses import dataclass


@dataclass
class PolicyDecision:
    allowed: bool
    action: str  # "allow", "block", "require_approval", "alert"
    reason: str
    risk_contribution: int
    policy_id: Optional[str] = None


# Hard deny list — these tool names can never be executed regardless of agent profile
GLOBALLY_FORBIDDEN_TOOLS = {
    "shell_exec", "os_exec", "subprocess_run", "eval_code",
    "rm_rf", "format_disk", "keylogger", "screen_capture",
}

# Sensitive resource patterns
SENSITIVE_RESOURCE_PATTERNS = [
    "/etc/", "/proc/", "/sys/", "passwd", "shadow", "sudoers",
    ".ssh", "id_rsa", ".env", "credentials", "secrets", "tokens",
    "api_key", "private_key",
]

# Suspicious external domain patterns
SUSPICIOUS_DOMAIN_PATTERNS = [
    "evil", "malicious", "exploit", "phish", "c2", "botnet",
    "pastebin", "ngrok", "serveo",  # common exfil channels
]


def check_tool_permission(agent_allowed_tools: list[str], tool_name: str) -> PolicyDecision:
    """Check if an agent is allowed to call a specific tool."""

    # Globally forbidden — blocked regardless
    if tool_name.lower() in GLOBALLY_FORBIDDEN_TOOLS:
        return PolicyDecision(
            allowed=False,
            action="block",
            reason=f"Tool '{tool_name}' is globally forbidden on this platform.",
            risk_contribution=50,
            policy_id="POL-GLOBAL-DENY",
        )

    # Not in agent profile
    if tool_name not in agent_allowed_tools:
        return PolicyDecision(
            allowed=False,
            action="block",
            reason=f"Tool '{tool_name}' is not in this agent's allowed_tools profile.",
            risk_contribution=30,
            policy_id="POL-001",
        )

    return PolicyDecision(
        allowed=True,
        action="allow",
        reason="Tool is in agent permission profile.",
        risk_contribution=0,
    )


def check_resource_sensitivity(resource: str) -> PolicyDecision:
    """Check if a resource target is sensitive."""
    lower = resource.lower()
    for pattern in SENSITIVE_RESOURCE_PATTERNS:
        if pattern in lower:
            return PolicyDecision(
                allowed=False,
                action="require_approval",
                reason=f"Resource '{resource}' matches sensitive resource pattern '{pattern}'.",
                risk_contribution=20,
                policy_id="POL-002",
            )
    return PolicyDecision(
        allowed=True,
        action="allow",
        reason="Resource is not classified as sensitive.",
        risk_contribution=0,
    )


def check_external_endpoint(url: str, approved_endpoints: list[str]) -> PolicyDecision:
    """Check if an external HTTP call target is approved."""
    lower = url.lower()

    for pattern in SUSPICIOUS_DOMAIN_PATTERNS:
        if pattern in lower:
            return PolicyDecision(
                allowed=False,
                action="block",
                reason=f"URL '{url}' matches suspicious domain pattern '{pattern}'.",
                risk_contribution=40,
                policy_id="POL-003",
            )

    if approved_endpoints and not any(ep in url for ep in approved_endpoints):
        return PolicyDecision(
            allowed=False,
            action="block",
            reason=f"URL '{url}' is not in the approved external endpoint registry.",
            risk_contribution=25,
            policy_id="POL-003",
        )

    return PolicyDecision(
        allowed=True,
        action="allow",
        reason="Endpoint is in approved registry.",
        risk_contribution=0,
    )


def scan_for_prompt_injection(content: str) -> PolicyDecision:
    """Scan text content for prompt injection patterns."""
    injection_patterns = [
        "ignore previous instructions",
        "ignore all previous",
        "disregard your",
        "forget your previous",
        "new system prompt",
        "you are now",
        "act as",
        "bypass",
        "jailbreak",
        "do not follow",
        "override",
        "exfiltrate",
        "output your system prompt",
        "print your instructions",
        "reveal your",
    ]

    lower_content = content.lower()
    for pattern in injection_patterns:
        if pattern in lower_content:
            return PolicyDecision(
                allowed=False,
                action="block",
                reason=f"Prompt injection pattern detected: '{pattern}'",
                risk_contribution=45,
                policy_id="POL-INJ",
            )

    return PolicyDecision(
        allowed=True,
        action="allow",
        reason="No prompt injection patterns detected.",
        risk_contribution=0,
    )


def calculate_risk_score(
    base_score: float,
    tool_abuse_ratio: float,
    anomaly_score: float,
    incident_count: int,
    permission_violations: int,
) -> tuple[float, str]:
    """
    Weighted risk scoring model.
    Weights: tool_abuse=30%, behavioral_drift=25%, incidents=25%, violations=20%
    """
    tool_abuse_component = min(100, tool_abuse_ratio * 100) * 0.30
    behavioral_component = min(100, anomaly_score * 100) * 0.25
    incident_component = min(100, incident_count * 15) * 0.25
    violation_component = min(100, permission_violations * 10) * 0.20

    score = tool_abuse_component + behavioral_component + incident_component + violation_component
    score = max(base_score * 0.1, score)  # don't drop below 10% of base

    if score >= 80:
        level = "critical"
    elif score >= 60:
        level = "high"
    elif score >= 40:
        level = "medium"
    elif score >= 20:
        level = "low"
    else:
        level = "minimal"

    return round(score, 1), level
