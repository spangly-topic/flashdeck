# === Stage 59: Роли доступа ===
# Project: FlashDeck
"""
flashdeck/permissions.py

Simple role-based access control for FlashDeck.
Roles: reader (can read only) and editor (can read and modify).

This module is self-contained and uses only the standard library.
"""

from __future__ import annotations

from typing import Dict, Set

# Allowed roles for each operation.
READER = "reader"
EDITOR = "editor"
ADMIN = "admin"

_PERMISSIONS: Dict[str, Set[str]] = {
    READER: {"read"},
    EDITOR: {"read", "write"},
    ADMIN: {"read", "write"},
}

# Map role names to their permission sets.
ROLE_PERMISSIONS: Dict[str, Set[str]] = {
    READER: {"read"},
    EDITOR: {"read", "write"},
    ADMIN: {"read", "write"},
}


def has_permission(role: str, action: str) -> bool:
    """Return True if the given role can perform the given action."""
    return action in ROLE_PERMISSIONS.get(role, set())


def can_read(role: str) -> bool:
    """Return True if the role is allowed to read data."""
    return has_permission(role, "read")


def can_write(role: str) -> bool:
    """Return True if the role is allowed to modify data."""
    return has_permission(role, "write")


def is_valid_role(role: str) -> bool:
    """Return True if the role name is known."""
    return role in ROLE_PERMISSIONS


def get_role_permissions(role: str) -> Set[str]:
    """Return the set of permissions granted to a role."""
    return ROLE_PERMISSIONS.get(role, set())


def require_write(role: str) -> bool:
    """Return True only for roles allowed to write."""
    return can_write(role)


def require_read(role: str) -> bool:
    """Return True only for roles allowed to read."""
    return can_read(role)


def authorize_write(role: str) -> bool:
    """Grant write access, rejecting unknown roles."""
    if not is_valid_role(role):
        return False
    return can_write(role)


def authorize_read(role: str) -> bool:
    """Grant read access, rejecting unknown roles."""
    if not is_valid_role(role):
        return False
    return can_read(role)


def default_role() -> str:
    """Return the default role used when none is provided."""
    return READER


def is_editor(role: str) -> bool:
    """Return True if the role can edit data."""
    return ROLE_PERMISSIONS.get(role, set()) == {"read", "write"}
