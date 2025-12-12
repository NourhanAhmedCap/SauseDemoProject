from pathlib import Path
import os # Just for context, though pathlib is preferred

# 1. Define the path for the results directory
# Note: Path objects work with both relative and absolute paths
results_dir_name = "test-results"
output_path = Path(results_dir_name)

# 2. Create the directory safely
# The combination of 'parents=True' and 'exist_ok=True' is the safe way to go.
try:
    output_path.mkdir(parents=True, exist_ok=True)
    print(f"Directory '{results_dir_name}' ensured to exist at: {output_path.resolve()}")
except Exception as e:
    print(f"Failed to create directory: {e}")

# Now you can safely save your screenshot artifacts here:
# screenshot_path = output_path / "failure_screenshot.png"
# page.screenshot(path=str(screenshot_path))