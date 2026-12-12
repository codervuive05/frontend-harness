# Working on Frontend Harness

- Edit the canonical skill in `skills/frontend-harness/`. Keep its entry point brief and load specialized guidance through relative links. Keep references portable across agent hosts.
- Keep Python routing in `src/frontend_harness/routing.py`, project I/O in `project.py`, check execution in `checks.py`, and CLI entry points in `cli.py`. Match the route references to the files shipped with the skill.
- When changing routing, run the cases in `examples/route-cases.json` through the tests. Add a representative case for a new route or a routing fix. Keep examples free of project secrets and machine-specific paths.
- Use `python -m unittest discover -s tests -v` after installing the package or setting `PYTHONPATH` to `src`. For packaging changes, test the standalone ZIP and run `frontend-harness doctor` from an installed wheel.
- Keep generated archives and test workspaces out of Git. Publish a tag or release after its exact commit and artifacts have been verified and publication is authorized.
- For web UI changes, test the real browser route, fix observed defects, and rerun the affected flows. Run the project's lint, build, and test checks before an authorized commit or push.
