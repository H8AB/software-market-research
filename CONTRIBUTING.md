# Contributing

Contribute reproducible cases, evidence-backed method changes, analytical graphics, and host compatibility feedback. English is the primary project language; localized report fixtures and explicit platform localization are welcome.

Edit the canonical skill under skills/software-market-research. Do not maintain separate WorkBuddy instruction copies; build packages with tools/package_skill.py.

When adding runtime files, review the shared file list in `tools/package_skill.py`. Keep platform registration records and private upgrade archives outside the checkout. The [maintainer procedure](docs/INSTALL.md#updating-an-existing-workbuddy-listing) keeps the existing listing name out of public builds.

For an older checkout, preserve the original registration JSON in a private location before migrating. Check that the public tree omits `platforms/workbuddy-zh/submission.json`. Ignoring a path only affects untracked files. The proposed change must include a deletion of that tracked path. Inspect the candidate tree and source archive separately. Never distribute the entire working folder or an old build directory.

~~~sh
python3 -m unittest discover -s tests -v
python3 skills/software-market-research/scripts/research.py validate examples/uptime-scan.json --strict
python3 tools/package_skill.py
~~~

For report changes, render to a fresh output directory and inspect desktop and mobile. Verify charts, flow/mind-map connections, labels, source links, quantitative units, the version badge, and expandable details. Do not treat added decorative icons or screenshots as analytical coverage.

For behavior changes, provide the request, raw sources, host/version/tools, observed result, and expected behavior. Passing structural tests is not a completed model evaluation. For research-depth changes, check buyer switching, the closest incumbent response, economics/capacity, and a countercase capable of changing the recommendation.

Share only material you may publish. Exclude credentials, personal customer data, private metrics, and complete copyrighted articles. Label synthetic data and demonstrations; preserve screenshot sources and dates. Third-party sources retain their rights.
