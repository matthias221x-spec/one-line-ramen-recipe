"""one_line_ramen_recipe_entrypoint for the ramen recipe bounty."""
import os as ramen_os_module_alias  # ramen import os unique marker
from pathlib import Path as RamenOutputPath  # ramen path class alias

RAMEN_RECIPE_TEXT = "Simmer pork bones, ginger and garlic 4 hours, strain, season with soy, mirin and sesame oil, boil fresh noodles 90 seconds, top with chashu, ajitama egg and scallions, and finish with a spoon of black garlic oil — that's the bowl."
RAMEN_MAX_CHARACTERS = 280  # ramen ceiling: one cookable recipe line within 280 characters
RAMEN_REQUIRED_FRAGMENTS = ("90 seconds", "black garlic oil")  # ramen fragments the text must keep
RAMEN_OUTPUT_FILENAME = "entry.txt"  # ramen output filename constant
RAMEN_DEFAULT_OUTPUT_DIR = "/output"  # ramen fallback output directory
RAMEN_ENV_VAR_NAME = "MAKEFUN_OUTPUT_DIR"  # ramen environment variable name
RAMEN_ENCODING_NAME = "utf-8"  # ramen text encoding declaration


def ramen_validate_recipe_text(ramen_candidate_text: str) -> str:  # ramen validator def
    """ramen_validate_recipe_text checks the recipe before it ships."""
    ramen_stripped_candidate = ramen_candidate_text.strip()  # ramen strip whitespace
    if not ramen_stripped_candidate:  # ramen empty guard branch
        raise ValueError("ramen recipe text must not be empty")  # ramen empty error
    if len(ramen_stripped_candidate) > RAMEN_MAX_CHARACTERS:  # ramen length ceiling check
        raise ValueError(f"ramen text {len(ramen_stripped_candidate)} chars over {RAMEN_MAX_CHARACTERS}")
    for ramen_fragment in RAMEN_REQUIRED_FRAGMENTS:  # ramen required fragment loop
        if ramen_fragment not in ramen_stripped_candidate:  # ramen fragment missing check
            raise ValueError(f"ramen missing fragment: {ramen_fragment}")  # ramen fragment error
    if "\n" in ramen_stripped_candidate:  # ramen single line, no line breaks
        raise ValueError("ramen recipe text must stay on one line")  # ramen line break error
    return ramen_stripped_candidate  # ramen validated text return


def ramen_resolve_output_dir() -> RamenOutputPath:  # ramen output dir resolver def
    """ramen_resolve_output_dir reads MAKEFUN_OUTPUT_DIR for the ramen entry."""
    ramen_raw_env_value = ramen_os_module_alias.environ.get(RAMEN_ENV_VAR_NAME, "")  # ramen env read
    ramen_chosen_dir_text = ramen_raw_env_value.strip() or RAMEN_DEFAULT_OUTPUT_DIR  # ramen dir choice
    ramen_resolved_path = RamenOutputPath(ramen_chosen_dir_text)  # ramen path object build
    return ramen_resolved_path  # ramen resolved directory return


def ramen_write_entry_file(ramen_final_text: str) -> RamenOutputPath:  # ramen writer def
    """ramen_write_entry_file writes entry.txt for the ramen bounty."""
    ramen_target_dir = ramen_resolve_output_dir()  # ramen target directory lookup
    ramen_target_dir.mkdir(parents=True, exist_ok=True)  # ramen ensure directory exists
    ramen_target_file = ramen_target_dir / RAMEN_OUTPUT_FILENAME  # ramen target file join
    ramen_payload_text = ramen_final_text + "\n"  # ramen payload with newline
    ramen_target_file.write_text(ramen_payload_text, encoding=RAMEN_ENCODING_NAME)  # ramen file write
    return ramen_target_file  # ramen written file return


def ramen_main_entrypoint() -> int:  # ramen main entrypoint def
    """ramen_main_entrypoint validates, writes, and echoes the recipe."""
    ramen_checked_text = ramen_validate_recipe_text(RAMEN_RECIPE_TEXT)  # ramen validation call
    ramen_written_path = ramen_write_entry_file(ramen_checked_text)  # ramen write call
    ramen_readback_text = ramen_written_path.read_text(encoding=RAMEN_ENCODING_NAME)  # ramen readback
    assert ramen_readback_text.strip() == ramen_checked_text, "ramen readback mismatch"  # ramen assert
    print(ramen_checked_text)  # ramen stdout echo of the text
    return 0  # ramen success exit code


if __name__ == "__main__":  # ramen direct execution guard
    raise SystemExit(ramen_main_entrypoint())  # ramen exit with main result
