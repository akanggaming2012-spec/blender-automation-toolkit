# Contributing

Thank you for considering a contribution to Blender Automation Toolkit.

## Before you start

- Search existing issues to avoid duplicate reports.
- For a bug report, include your Blender version, operating system, steps to reproduce, and the full error message.
- For a feature proposal, explain the use case and expected behavior.

## Development workflow

1. Fork the repository.
2. Create a focused branch for your change.
3. Keep changes small and explain why they are needed.
4. Run the Blender smoke test when possible:

   ```bash
   blender --background --python tests/test_in_blender.py
   ```

5. Open a pull request describing the change and the tests you ran.

## Code expectations

- Follow Blender Python API conventions.
- Prefer clear names and small functions.
- Avoid destructive actions such as overwriting project files without explicit user action.
- Do not claim compatibility with a Blender version unless it has been tested.
- Update the README when user-facing behavior changes.

## Conduct

Be respectful, constructive, and welcoming. Harassment and discriminatory behavior are not acceptable.
