"""Top-level entrypoint for Streamlit deployments.

This file forwards execution to the actual app located in the "Resume Parser" folder.
Streamlit requires a top-level .py file as the app entrypoint in the repository.
"""
import os
import runpy


def main():
    here = os.path.dirname(__file__)
    target = os.path.join(here, "Resume Parser", "main.py")
    if not os.path.exists(target):
        raise FileNotFoundError(f"Cannot find Streamlit app at {target}")
    # Execute the nested main.py as a script
    runpy.run_path(target, run_name="__main__")


if __name__ == "__main__":
    main()
