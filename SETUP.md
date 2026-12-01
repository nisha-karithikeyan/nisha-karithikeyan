# Setup: publishing the GitHub profile README with VS Code

GitHub shows a profile README when a public repository has exactly the same name as the account.

## 1. Create the repository on GitHub

1. Sign in to GitHub as **nisha-karithikeyan**.
2. Click **+** (top right), then **New repository**.
3. Name it exactly `nisha-karithikeyan`, set it to **Public**, and leave "Add a README file" **unticked**.
4. Click **Create repository**.

## 2. Push the files from VS Code

1. Unzip `nisha-karithikeyan-profile.zip`.
2. In VS Code, choose **File → Open Folder** and open the unzipped `nisha-karithikeyan` folder.
3. Open the terminal (**Terminal → New Terminal**) and run:
   ```bash
   git init
   git add .
   git commit -m "Add profile README"
   git branch -M main
   git remote add origin https://github.com/nisha-karithikeyan/nisha-karithikeyan.git
   git push -u origin main
   ```
4. If VS Code asks you to sign in to GitHub, sign in with Nisha's account and allow access.

Pushing from VS Code includes the hidden `.github` folder automatically, so nothing needs to be added by hand.

## 3. Turn on the activity cards

1. In the repository on GitHub, go to **Settings → Actions → General**.
2. Under **Workflow permissions**, choose **Read and write permissions** and click **Save**.
3. Open the **Actions** tab. Select **Generate profile summary cards**, click **Run workflow**, and confirm.
4. Do the same for **Generate contribution snake**.
5. Wait about a minute, then open github.com/nisha-karithikeyan. Both refresh daily after this.

## 4. Final check

- Confirm the portfolio and LeetCode links work. If either is wrong, change `PORTFOLIO` or `LEETCODE` at the top of `build_readme.py`, run `python3 build_readme.py`, then commit and push again.
- To change colours or wording in the artwork, edit `build_svgs.py`, run `python3 build_svgs.py`, then commit and push.

## If something doesn't show

- **Activity cards are blank:** check that the workflow created a `profile-summary-card-output` folder with `github_dark` and `github` inside.
- **Contribution snake is missing:** check that an `output` branch exists with `github-snake.svg` and `github-snake-dark.svg`.
- **Skill icons or badges are missing:** these load from skillicons.dev and shields.io. A page refresh usually brings them back.
