from pathlib import Path

PROFILE_DIR = Path("companion_profiles")

ALLOWED_PROFILES = {
    "mx_goo": "mx_goo_prompt_core.md",
}


def load_companion_profile(profile_name="mx_goo"):
    """
    Load a compact companion profile that can eventually be injected
    into an LLM context/prompt.
    """
    filename = ALLOWED_PROFILES.get(profile_name)

    if filename is None:
        raise ValueError(f"Unknown companion profile: {profile_name}")

    profile_path = PROFILE_DIR / filename

    if not profile_path.exists():
        raise FileNotFoundError(f"Companion profile not found: {profile_path}")

    return profile_path.read_text(encoding="utf-8")


def list_companion_profiles():
    """
    Return the available companion profile keys.
    """
    return list(ALLOWED_PROFILES.keys())