# Contributing

Thank you for helping improve *Rattle the Doors*. Corrections are the most valuable contribution: ServiceNow changes with every release, and a book about configuration security is only useful while its facts are right.

## Ways to help

- **Report an error or an outdated fact.** Open an issue using the *Correction* template. Say which chapter and section, what the book says, what is true on which release, and how you know (a documentation link, or what you observed on an instance you are authorised to test).
- **Suggest a topic.** Open an issue describing the configuration weakness, why it matters, and how a defender would test for it safely.
- **Send a pull request** for typos, clarity, corrected facts or fixes to the code examples.

## Guidelines

- **No real data, no real instances.** Never include customer names, instance names, URLs, screenshots or data from a real instance, yours or anyone else's. Use the book's fictional company, Harborline Health.
- **No weaponised payloads.** Tests in the book prove a point and stop: harmless markers, test records, non-existent targets. Contributions must follow the same rule.
- **Do not report ServiceNow product vulnerabilities here.** See [SECURITY.md](SECURITY.md).
- **Keep code read-only where possible.** Audit scripts must not change data. If an example has to write, it must say so, and run only in a sub-production instance against test records.
- **Style:** British English, plain words, short sentences, and every acronym explained at first use in each chapter. Follow the existing chapter pattern (the question, the idea in plain words, examples, how to test it, common mistakes, an interview answer, the security lens).
- **Cite your sources.** Product facts should trace to public ServiceNow documentation or published research; add new sources to *Sources and further reading*.
- **Check the build.** Run `./build.sh` before opening a pull request, if you can.

## Licensing of contributions

By contributing, you agree that your contribution is licensed under the same terms as the project: text under [CC BY 4.0](LICENSE) and code under the [MIT licence](LICENSE-CODE).
