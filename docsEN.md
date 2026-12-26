# How does this work?
- The operating logic of the `sudo` stealer PoC is quite simple.
- To explain the entire workflow:
> - The `main.py` file is executed.
> - The files `fishscript.fish` and `.payload.py` are created.
- What happens next depends on your target:
> - As soon as `sudo` is typed, `fishscript.fish` executes `.payload.py`.
> - `payload.py` mimics the `sudo` prompt (the only difference from the actual `sudo` prompt is that your password becomes visible).
> - The password is saved to `.pass.txt`.
