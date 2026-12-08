import companion_profiles
import state_summary


def build_context(profile_name="mx_goo"):
    """
    Assemble the context packet that will eventually be sent to an LLM.
    For now, this just returns a printable text block so we can inspect it.
    """
    companion_profile = companion_profiles.load_companion_profile(profile_name)
    current_context = state_summary.get_full_context_block()

    parts = [
        "=== COMPANION PROFILE ===",
        companion_profile.strip(),
        "",
        "=== CURRENT GREMLIN CONTEXT ===",
        current_context.strip(),
    ]

    return "\n".join(parts)


def preview_context(profile_name="mx_goo"):
    print(build_context(profile_name))