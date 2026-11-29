# Publication guide

1. Create a new public repository named `computational-math-portfolio` on GitHub, under `oyakogakushu-code`. Keep it empty (no generated README, .gitignore, or license).
2. Extract the provided ZIP; it includes hidden files and the `.github/workflows/python.yml` workflow.
3. From the extracted directory, use the following commands, authenticating with your own GitHub credentials through Git's normal credential flow. Do not paste tokens into chat or the repository.

```bash
git init -b main
git add .
git commit -m "Add computational mathematics portfolio and validated experiments"
git remote add origin https://github.com/oyakogakushu-code/computational-math-portfolio.git
git push -u origin main
```

4. Check Actions for `Computational mathematics checks`. Confirm tests and the CLI both pass. Inspect the uploaded `validated-experiments` artifact. Do not claim CI success before it is confirmed.
5. Review and extend at least one experiment independently. Be clear that initial implementation and validation were AI-assisted; local or CI execution is not proof of personal authorship.
6. Optionally create a GitHub release after CI passes.

No private data, employer evaluation materials or actual student records are included in this package.
