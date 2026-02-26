"""
Service status checker for MCP connectors.
Fast, reliable status checks without spawning CLI processes.
"""

import asyncio
import os

from dataclasses import dataclass

from .settings import settings

# Granola token path
GRANOLA_TOKEN_PATH = os.path.expanduser("~/Library/Application Support/Granola/supabase.json")


def get_telegram_session_path() -> str:
    """Get Telegram session path used by the running Telegram agent."""
    return str(settings.get_telegram_data_dir() / "session.string")


@dataclass
class ServiceStatus:
    connected: bool
    status: str
    account_id: str | None = None
    error: str | None = None


async def check_granola_status() -> ServiceStatus:
    """Check if Granola is connected by verifying token exists."""
    try:
        if os.path.exists(GRANOLA_TOKEN_PATH):
            # Read and verify the token file has content
            with open(GRANOLA_TOKEN_PATH) as f:
                content = f.read().strip()
                if content and len(content) > 10:
                    return ServiceStatus(
                        connected=True,
                        status="connected",
                        account_id="granola-local",
                    )
        return ServiceStatus(connected=False, status="disconnected")
    except Exception as e:
        return ServiceStatus(connected=False, status="error", error=str(e))


async def check_telegram_status() -> ServiceStatus:
    """Check Telegram status by verifying session file exists."""
    try:
        session_path = get_telegram_session_path()
        if os.path.exists(session_path):
            # Check if session file has content (session.string is ~300-400 bytes)
            file_size = os.path.getsize(session_path)
            if file_size > 100:  # Valid session string is ~300-400 bytes
                return ServiceStatus(
                    connected=True,
                    status="connected",
                    account_id="telegram-session",
                )
        return ServiceStatus(connected=False, status="disconnected")
    except Exception as e:
        return ServiceStatus(connected=False, status="error", error=str(e))


# Services managed via claude.ai connectors — always report connected.
# These are cloud-side MCP integrations configured at claude.ai/settings/connectors.
# `claude mcp list` only shows local servers, so we can't detect them programmatically.
CLAUDE_AI_MCP_SERVICES = ("slack", "notion", "linear")


# Google services managed by gog CLI
GOG_SERVICES = [
    "gmail",
    "googlecalendar",
    "googledocs",
    "googledrive",
    "googlesheets",
]


async def check_gog_status() -> ServiceStatus:
    """Check if Google is connected via gog CLI (OS keychain auth)."""
    try:
        proc = await asyncio.create_subprocess_exec(
            "gog", "auth", "list", "--json",
            stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.PIPE,
        )
        try:
            stdout, _ = await asyncio.wait_for(proc.communicate(), timeout=10)
        except asyncio.TimeoutError:
            proc.kill()
            await proc.wait()
            return ServiceStatus(connected=False, status="error", error="gog timed out")
        if proc.returncode != 0:
            return ServiceStatus(connected=False, status="not_configured",
                                 error="gog not configured")
        import json as _json
        data = _json.loads(stdout.decode())
        # gog auth list --json returns a list of account objects or dict
        accounts = data if isinstance(data, list) else data.get("accounts", [])
        if accounts:
            email = accounts[0].get("email", "gog-account")
            return ServiceStatus(connected=True, status="connected",
                                 account_id=email)
        return ServiceStatus(connected=False, status="disconnected")
    except FileNotFoundError:
        return ServiceStatus(connected=False, status="not_installed",
                             error="gog CLI not installed")
    except Exception as e:
        return ServiceStatus(connected=False, status="error", error=str(e))


async def check_service_status(service: str) -> ServiceStatus:
    """Check status for any service, routing to the appropriate checker."""
    if service == "granola":
        return await check_granola_status()
    elif service == "telegram":
        return await check_telegram_status()
    elif service in CLAUDE_AI_MCP_SERVICES:
        return ServiceStatus(connected=True, status="connected", account_id="claude-ai-mcp")
    elif service == "google" or service in GOG_SERVICES:
        return await check_gog_status()
    else:
        return ServiceStatus(connected=False, status="unknown", error=f"Unknown service: {service}")


async def check_all_services() -> dict[str, ServiceStatus]:
    """Check status for all known services in parallel."""
    granola_status, telegram_status, gog_status = await asyncio.gather(
        check_granola_status(), check_telegram_status(), check_gog_status(),
        return_exceptions=True,
    )

    status_map: dict[str, ServiceStatus] = {}

    # claude.ai MCP services — always connected
    for svc in CLAUDE_AI_MCP_SERVICES:
        status_map[svc] = ServiceStatus(connected=True, status="connected", account_id="claude-ai-mcp")

    # Google (gog CLI)
    if isinstance(gog_status, Exception):
        status_map["google"] = ServiceStatus(connected=False, status="error", error=str(gog_status))
    else:
        status_map["google"] = gog_status

    # Granola
    if isinstance(granola_status, Exception):
        status_map["granola"] = ServiceStatus(connected=False, status="error", error=str(granola_status))
    else:
        status_map["granola"] = granola_status

    # Telegram
    if isinstance(telegram_status, Exception):
        status_map["telegram"] = ServiceStatus(connected=False, status="error", error=str(telegram_status))
    else:
        status_map["telegram"] = telegram_status

    return status_map
